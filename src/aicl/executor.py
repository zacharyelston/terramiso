from google.protobuf.json_format import MessageToDict, ParseDict
from google.protobuf.struct_pb2 import Struct
import grpc
import proto.provider_pb2 as provider_pb2
from aicl.state.manager import ResourceState
from aicl.evaluator import HCLEvaluator

class Executor:
    def __init__(self, providers, state_manager):
        self.providers = providers
        self.state_manager = state_manager
        self.evaluator = HCLEvaluator(state_manager)

        # Map resource types to provider names
        self.resource_to_provider = {
            'loader_files': 'loader',
            'text_splitter': 'text_splitter',
            'embedding': 'openai',
            'azure_openai_embedding': 'azure_openai',
            'chat': 'openrouter',
            'naga_completion': 'naga',
            'upsert': 'pinecone',
            'query': 'pinecone',
        }

    def execute_node(self, node_id, resource_map):
        res_type, res_name, config_attrs = resource_map[node_id]
        
        # Progress logging
        print(f"🔄 Executing: {res_name} ({res_type})")

        # Map resource type to provider name
        provider_name = self.resource_to_provider.get(res_type)
        if not provider_name:
            # Fallback to old behavior for backward compatibility
            provider_name = res_type.split('_')[0]

        provider = self.providers.get(provider_name)
        if not provider:
            raise Exception(f"Provider '{provider_name}' not found for resource '{res_name}'")

        # Add resource metadata BEFORE resolving so it's available in the config
        # Use camelCase to avoid Protobuf field name transformation issues
        config_attrs_with_metadata = {**config_attrs}
        config_attrs_with_metadata['aiclResourceName'] = res_name
        config_attrs_with_metadata['aiclResourceType'] = res_type

        # Build evaluation context from current state
        context = self.evaluator.build_context()

        # Resolve all interpolations in config
        resolved_config = self.evaluator.resolve_config(config_attrs_with_metadata, context)

        config_struct = self._dict_to_struct(resolved_config)
        req = provider_pb2.ApplyResourceChangeRequest(type_name=res_type, config=config_struct)

        try:
            response = provider.stub.ApplyResourceChange(req)
            state = response.new_state

            attributes = MessageToDict(state.attributes)
            metadata = MessageToDict(state.metadata)
            resource_state = ResourceState(
                id=state.id, type=state.type, provider=provider_name,
                attributes=attributes, metadata=metadata, status=state.status
            )
            self.state_manager.add_resource(resource_state)
            print(f"  + Resource '{res_name}' ({state.id}) created successfully.")
        except grpc.RpcError as e:
            print(f"Error applying resource {res_name}: {e.details()}")
            # self.destroy() # This should be handled in the engine
            raise

    def _dict_to_struct(self, d: dict) -> Struct:
        s = Struct()
        ParseDict(d, s)
        return s