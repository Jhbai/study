import grpc
import greeter_pb2
import greeter_pb2_grpc
from concurrent import futures

# for k8s health check
from grpc_health.v1 import health
from grpc_health.v1 import health_pb2
from grpc_health.v1 import health_pb2_grpc

class GreeterServicer(greeter_pb2_grpc.GreeterServicer):
    def SayHello(self, request, context):
        return greeter_pb2.HelloReply(message=f"Hello, {request.name}! 來自 K8s gRPC 服務")

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    # register the business logic service
    greeter_pb2_grpc.add_GreeterServicer_to_server(GreeterServicer(), server)

    # if needed, you can register the k8s health check service
    health_servicer = health.HealthServicer()
    health_pb2_grpc.add_HealthServicer_to_server(health_servicer, server)
    health_servicer.set("", health_pb2.HealthCheckResponse.SERVING) # Set the service status as SERVING

    # Binding the port, TLS hand over to ingress/service mesh(istio/envoy)
    port = "50051"
    server.add_insecure_port(f"[::]:{port}")
    server.start()

    # For the k8s gracefully terminste the pods ()
    try:
        server.wait_for_termination() # Thread is non-blocking, so avoid the threads exeucte the code and exit, causes CrashLoopBackOff error, use wait_for_termination to let it sleep (consume no resources).
    except KeyboardInterrupt:
        server.stop(grace=5)

if __name__ == "__main__":
    serve()
