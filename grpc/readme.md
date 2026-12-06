# The whole 
## Packages Install

Please install the following packages when gprc is needed to use:

``` shell
pip install grpcio grpcio-tools grpcio-health-checking
```

## The Folder Structure

<img width="252" height="252" alt="image" src="https://github.com/user-attachments/assets/e8eed366-bf1b-4fcd-9f0d-9e066d35e99e" />

## Compile command

we need to compile the proto files into python code

``` shell
python -m grpc_tools.protoc \
  -I./protos \
  --python_out=. \
  --pyi_out=. \
  --grpc_python_out=. \
  ./protos/greeter.proto
```

## Run the service

Use service.py as the server code to run the server which you can use

``` shell
python -B -m server
```

## Requests the service

You can request the server via client.py code for validation:

``` shell
python -B -m client
```

### Notice

Since every client code wants to request the service, need the compiled ```pb2``` and ```pb2_grpc``` (or the original ```.proto``` file can be another options)
