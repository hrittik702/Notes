Docker is a platform used for managing Container and images.
## It works on my machine !

1. Dependency Replication while team project development.
2. Dependency miss match problem while sharing with team mates working on same project.

 ![[Draw.excalidraw|563]]

## Docker Container : 

1. It is collection of ==project + dependecies==. 
2. It can be shared with any other team member using docker image.
3. It is portable through docker images.
4. It can be referred as a object of Class `Docker Image`.
5. It allows us to use different versions of same dependency or application in different containers. 

![[Container.svg|577]]

## Docker Image :

1.  It is like a class for a container `Object` that is used for creating multiples containers by the same image.

```mermaid
flowchart TD
    A[Docker Image] --> C(Container 1)
    A --> B(Container 2)
    A --> D(Container 3)
```

2. It a set of instructions -> how to build a docker container.
3. Container is not that one shared with team mates, it is the Docker Image of that container which is shared and then later uses to create multiple containers.

## Docker Image vs Docker Container

A ==Docker image is a read-only blueprint== containing your application code, libraries, and dependencies, whereas a ==container is the live, running instance== of that image executing on the host machine.
 
|**Feature**|**Docker Image**|**Docker Container**|
|---|---|---|
|**State**|Read-only, immutable template.|Writable, active, and running instance.|
|**Analogy**|Program (executable file on disk).|Process (running application using RAM/CPU).|
|**Composition**|Made of stacked, read-only layers.|Adds a thin, writable layer on top of the image layers.|
|**Storage**|Stored on a local drive or pushed to a registry (Docker Hub).|Ephemeral; changes are lost when the container is deleted unless volumes are used.|
|**Creation**|Created using `docker build` (from a Dockerfile) or `docker pull`.|Created using `docker run` or `docker start` (from an image).|
|**Sharing**|This is the asset you distribute to your teammates.|You do not share the container itself; teammates create their own from your image.|
```mermaid
flowchart LR
    A(Container) --> |Stacked On| B(Layer 2)
    B --> |Stacked On| C(Layer 1)
    C --> |Stacked On| D(Base Layer Linux )
```

## Important Docker Commands :

1. Pulling a image from [docker hub](https://hub.docker.com/)
```bash
docker pull image_name       
```

2. See Docker images
```bash
docker images
```

3. List all containers
```bash
docker ps
docker ps -a
```

4. Run a image
```bash
docker run image_name
docker run -it image_name //interactive mode
```

5. Start and Stop a Container
```bash
docker start container_name OR container_id
docker stop container_name OR container_id
```


## Docker vs Virtual Machiens

Docker uses containerization to share the host operating system's kernel, making it exceptionally lightweight and fast, whereas Virtual Machines (VMs) run full, independent guest operating systems on a hypervisor, providing heavier but stricter hardware-level isolation.

| **Feature**              | **Docker (Containers)**                                                          | **Virtual Machine (VM)**                                                        |
| ------------------------ | -------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| **Architecture**         | Shares the host OS kernel via a container engine (e.g., Docker Daemon).          | Runs on a hypervisor (Type 1 or 2) with a dedicated Guest OS.                   |
| **Startup Time**         | Milliseconds to seconds (spins up like a standard process).                      | Minutes (requires a full OS boot sequence).                                     |
| **Resource Usage**       | Lightweight (Megabytes); dynamically shares CPU/RAM with the host.               | Heavy (Gigabytes); requires statically allocated RAM and storage.               |
| **Isolation & Security** | Process/namespace-level isolation; weaker boundary if the kernel is compromised. | Hardware-level isolation; highly secure, fully sandboxed environments.          |
| **Performance**          | Native or near-native throughput; zero hypervisor overhead.                      | Overhead is present due to hardware virtualization and Guest OS operations.     |
| **Portability**          | Highly portable; images run identically across any Docker-enabled host.          | Less portable; bound to hypervisor-specific formats (e.g., VMDK, VHD).          |
| **Primary Use Cases**    | Microservices, CI/CD pipelines, rapid scaling, stateless applications.           | Monolithic legacy applications, testing completely different operating systems. |

### The Workflow Lifecycle
Your notes touched on how they connect. Here is the exact terminal flow for how an image becomes a container:

1. **Code:** You write your app and create a `Dockerfile` (a set of instructions).
2. **Build:** You run `docker build` to package the app and dependencies into a **Docker Image**.
3. **Distribute:** You run `docker push` to send the image to a registry. Your teammate runs `docker pull` to download it.
4. **Execute:** Your teammate runs `docker run` to spin up a **Docker Container** from that image, ensuring the environment exactly matches yours. 