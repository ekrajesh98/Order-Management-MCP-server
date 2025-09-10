#!/bin/bash
set -e

if [ "$APP_ENVIRONMENT" = "local" ]; then
        echo "Starting MCP server in local environment without OpenTelemetry..."
        fastmcp run src/main.py:mcp \
                --transport "$APP_TRANSPORT" \
                --host "$APP_HOST" \
                --port "$APP_PORT"
else
        echo "Starting MCP server with OpenTelemetry instrumentation..."
        exec opentelemetry-instrument \
                --traces_exporter=otlp \
                --logs_exporter=otlp \
                --metrics_exporter=otlp \
                fastmcp run src/main.py:mcp \
                --transport "$APP_TRANSPORT" \
                --host "$APP_HOST" \
                --port "$APP_PORT"
fi