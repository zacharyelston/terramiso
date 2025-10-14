#!/bin/bash
# Terramiso Docker Quick Start Script

set -e

echo "🚀 Terramiso Docker Quick Start"
echo "================================"
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed!"
    echo "   Please install Docker from: https://docs.docker.com/get-docker/"
    exit 1
fi

# Check if Docker Compose is available
if ! docker compose version &> /dev/null; then
    echo "❌ Docker Compose is not available!"
    echo "   Please install Docker Compose v2+"
    exit 1
fi

# Check if .env exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found!"
    echo ""
    echo "📝 Creating .env from template..."
    cp .env.example .env
    echo "✅ Created .env file"
    echo ""
    echo "⚠️  IMPORTANT: Edit .env and add your API keys before running experiments"
    echo "   Required keys:"
    echo "   - NAGA_API_KEY (for LLM access)"
    echo "   - PINECONE_API_KEY (for vector storage)"
    echo ""
    read -p "Press Enter to continue with hello-world test (no API keys needed)..."
fi

# Parse command line arguments
COMMAND=${1:-up}
EXPERIMENT=${2:-experiments/hello-world.aicl}

case $COMMAND in
    up|start)
        echo "🏗️  Building and starting Terramiso..."
        docker compose up --build
        ;;
    
    test)
        echo "🧪 Running test experiment: $EXPERIMENT"
        docker compose run --rm terramiso python3 run.py "$EXPERIMENT"
        ;;
    
    hello)
        echo "👋 Running hello-world test (no API keys required)..."
        docker compose run --rm terramiso python3 run.py experiments/hello-world.aicl
        ;;
    
    shell)
        echo "🐚 Starting interactive shell..."
        docker compose run --rm terramiso /bin/bash
        ;;
    
    down|stop)
        echo "🛑 Stopping Terramiso..."
        docker compose down
        ;;
    
    clean)
        echo "🧹 Cleaning up containers and images..."
        docker compose down --rmi all --volumes
        ;;
    
    logs)
        echo "📋 Showing logs..."
        docker compose logs -f
        ;;
    
    build)
        echo "🔨 Building containers..."
        docker compose build
        ;;
    
    *)
        echo "Usage: $0 {up|test|hello|shell|down|clean|logs|build} [experiment]"
        echo ""
        echo "Commands:"
        echo "  up        - Start all services (default)"
        echo "  test      - Run a specific experiment"
        echo "  hello     - Run hello-world test (no API keys needed)"
        echo "  shell     - Open interactive shell"
        echo "  down      - Stop all services"
        echo "  clean     - Remove all containers and images"
        echo "  logs      - Show container logs"
        echo "  build     - Build containers without starting"
        echo ""
        echo "Examples:"
        echo "  $0 hello                              # Run hello-world test"
        echo "  $0 test experiments/my-experiment.aicl # Run custom experiment"
        echo "  $0 shell                              # Open shell for debugging"
        exit 1
        ;;
esac

echo ""
echo "✅ Done!"
