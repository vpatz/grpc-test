#!/bin/bash
# Build the Docker images
podman build --tag grpctest_server -f Containerfile.server .
podman build --tag grpctest_client -f Containerfile.client .  

# Tag the server image for pushing to a registry
podman tag grpctest_server:latest quay.io/vinpath/grpctest_server:latest

# Push the server image to the registry
podman push quay.io/vinpath/grpctest_server:latest


# create network
# podman network create grpctest_network

# Run the server container
# podman run -it --network grpctest_network --name server grpctest_server:latest

# Run the client container
#podman run -it --network grpctest_network grpctest_client:latest
