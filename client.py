import grpc
import time
import hello_pb2
import hello_pb2_grpc

def run():

    count=1

    #with grpc.insecure_channel('grpctest_server:50051') as channel:
    #with grpc.insecure_channel('localhost:50051') as channel:
    #with grpc.insecure_channel('host.containers.internal:50051') as channel:
    with grpc.insecure_channel('grpc-greeter-server-route-grpc-test.apps-crc.testing:50051',
        options=(('grpc.enable_http_proxy', 0),)) as channel:
        stub = hello_pb2_grpc.GreeterStub(channel)
        while True:
            response = stub.SayHello(hello_pb2.HelloRequest(name='world'))
            print("Greeter client received: " + response.message)
            count += 1
            print(f"Sent {count} requests")
            time.sleep(2)

if __name__ == '__main__':
    run()