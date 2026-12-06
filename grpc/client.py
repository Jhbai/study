# The compiled code is requited when you need to requests to service
import grpc
import greeter_pb2
import greeter_pb2_grpc

def run():
    # Connect the local service for validation
    with grpc.insecure_channel("localhost:50051") as channel:
        stub = greeter_pb2_grpc.GreeterStub(channel)
        response = stub.SayHello(greeter_pb2.HelloRequest(name="Developer"))
        print("Receive the response:", response.message)

if __name__ == "__main__":
    run()
