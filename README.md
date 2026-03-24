# gRPC Python Example

This is a simple gRPC example with a Greeter service.

## Files

- `hello.proto`: Protocol buffer definition
- `hello_pb2.py`: Generated message classes
- `hello_pb2_grpc.py`: Generated gRPC stub classes
- `server.py`: gRPC server implementation
- `client.py`: gRPC client implementation
- `requirements.txt`: Python dependencies

## Usage

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Start the server:
   ```
   python3 server.py
   ```

3. In another terminal, run the client:
   ```
   python3 client.py
   ```

The client will send a "Hello world" request and print the response.

## Podman Usage

To run with Podman Compose:

1. Build and start the services:
   ```
   podman-compose up --build
   ```

This will start the server and client containers. The client will wait 5 seconds after the server starts, then continuously send messages every 10 seconds, and the server will print received messages.