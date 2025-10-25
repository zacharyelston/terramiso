# Redmine Issue: Add N1N.ai Provider to Terramiso

## Issue Details

**Project**: Terramiso  
**Tracker**: Feature  
**Subject**: Add N1N.ai API as a model provider  
**Priority**: Normal  
**Status**: New  
**Category**: Providers  

## Description

Add N1N.ai API as a new LLM provider to Terramiso. N1N API provides access to 400+ large language models through a single, OpenAI-compatible API.

### Background

N1N.ai (https://n1n.ai/) offers:
- Access to 400+ LLMs through unified API
- OpenAI-compatible endpoints (base URL: https://n1n.ai/v1/)
- Support for all major models (OpenAI, Anthropic, Gemini, Llama, etc.)
- Multimodal capabilities (text, images, video, audio)
- Competitive pricing (some models 1/10 of official price)
- Unified billing across all models

### Benefits for Terramiso Users

1. **Single API Key**: Access 400+ models without managing multiple API keys
2. **Cost Savings**: Competitive pricing compared to official APIs
3. **Model Flexibility**: Easy switching between models for different use cases
4. **Multimodal Support**: Future expansion to image/video/audio generation
5. **Unified Interface**: OpenAI-compatible, easy to integrate

### Proposed Solution

Create a new provider `n1n` that:
- Implements OpenAI-compatible chat completion API
- Supports model selection from 400+ available models
- Handles authentication via N1N API key
- Provides cost tracking and usage metrics
- Follows existing Terramiso provider patterns

## Technical Specifications

### API Compatibility
- Base URL: `https://n1n.ai/v1/`
- Authentication: Bearer token (API key)
- Endpoints: OpenAI-compatible
  - `/chat/completions` - Chat completion
  - `/completions` - Text completion
  - `/models` - List available models

### Provider Implementation

**File**: `providers/n1n/server.py`

**Required Features**:
- gRPC provider interface implementation
- OpenAI-compatible API client
- Model validation and selection
- Token counting and cost tracking
- Error handling and retries
- Streaming support (optional)

**Configuration**:
- Environment variable: `N1N_API_KEY`
- Default base URL: `https://n1n.ai/v1/`
- Configurable timeout and retry settings

### Resource Types

1. **n1n_completion** - Text/chat completion
   - `model` - Model identifier (e.g., "gpt-4", "claude-3-5-sonnet")
   - `prompt` - Input prompt or messages
   - `max_tokens` - Maximum tokens to generate
   - `temperature` - Sampling temperature
   - `top_p` - Nucleus sampling parameter
   - Returns: `response`, `usage`, `cost`

2. **n1n_chat** - Chat-based completion (future)
   - `model` - Model identifier
   - `messages` - Array of chat messages
   - `max_tokens` - Maximum tokens
   - Returns: `response`, `usage`, `cost`

## Acceptance Criteria

- [ ] N1N provider implements gRPC provider interface
- [ ] Supports chat completions via OpenAI-compatible API
- [ ] Handles authentication with N1N API key
- [ ] Validates model names against N1N's available models
- [ ] Tracks token usage and costs
- [ ] Includes error handling for API failures
- [ ] Passes baseline provider tests
- [ ] Documentation includes setup instructions
- [ ] Example AICL files demonstrate usage

## Testing Requirements

1. **Unit Tests**
   - API client initialization
   - Request formatting
   - Response parsing
   - Error handling

2. **Integration Tests**
   - Successful completion requests
   - Model validation
   - Cost calculation
   - Timeout handling

3. **Baseline Test**
   - Add to `baseline_all_providers.aicl`
   - Verify provider starts correctly
   - Validate completion request succeeds

## Documentation Requirements

- [ ] Provider README with setup instructions
- [ ] API key configuration guide
- [ ] Example AICL files
- [ ] Model selection guide
- [ ] Pricing information
- [ ] Troubleshooting guide

## Resources

- **Website**: https://n1n.ai/
- **API Documentation**: https://docs.n1n.ai/
- **Dashboard**: https://n1n.ai/console
- **Support**: help@n1n.ai

## Dependencies

- Existing Terramiso provider framework
- gRPC provider interface
- OpenAI Python client (for compatibility)
- Environment variable configuration

## Estimated Effort

- **Development**: 2-3 days
- **Testing**: 1 day
- **Documentation**: 0.5 day
- **Total**: 3.5-4.5 days

## Related Issues

- Similar to existing OpenRouter provider
- Similar to existing Naga provider
- Follows OpenAI provider pattern

## Notes

N1N API is OpenAI-compatible, so implementation should be straightforward by adapting existing OpenAI/OpenRouter provider code. The main difference is the base URL and potentially different model naming conventions.

## Assignee

TBD

## Watchers

- Product Team
- Engineering Team
- DevOps Team

---

**Created**: 2025-10-14  
**Updated**: 2025-10-14  
**Reporter**: System  
