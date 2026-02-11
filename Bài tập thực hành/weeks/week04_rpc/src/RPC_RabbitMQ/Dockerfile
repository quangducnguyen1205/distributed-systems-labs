FROM maven:3.9-eclipse-temurin-17 AS builder

WORKDIR /build

# Download RabbitMQ Java Client
RUN mkdir -p lib && \
    curl -L https://repo1.maven.org/maven2/com/rabbitmq/amqp-client/5.20.0/amqp-client-5.20.0.jar -o lib/amqp-client-5.20.0.jar && \
    curl -L https://repo1.maven.org/maven2/org/slf4j/slf4j-api/1.7.36/slf4j-api-1.7.36.jar -o lib/slf4j-api-1.7.36.jar && \
    curl -L https://repo1.maven.org/maven2/org/slf4j/slf4j-simple/1.7.36/slf4j-simple-1.7.36.jar -o lib/slf4j-simple-1.7.36.jar

# Copy Java source files
COPY *.java .

# Compile Java files
RUN javac -cp "lib/*:." RPCServer.java RPCClient.java

# Runtime stage
FROM eclipse-temurin:17-jre

WORKDIR /app

# Copy compiled classes and libraries
COPY --from=builder /build/*.class .
COPY --from=builder /build/lib lib/

# Default command runs the server
CMD ["java", "-cp", "lib/*:.", "RPCServer"]
