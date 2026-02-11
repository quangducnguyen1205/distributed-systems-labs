# Java Synchronization Exercises

This folder contains Java multithreading exercises demonstrating:
- Race conditions (no synchronization)
- Intrinsic locks (`synchronized` keyword)
- Explicit locks (`ReentrantLock`)

## Files

| File | Description |
|------|-------------|
| `ResourcesExploiter.java` | Shared resource without sync |
| `ThreadedWorkerWithoutSync.java` | Worker demonstrating race conditions |
| `ThreadedWorkerWithSync.java` | Worker using `synchronized` |
| `ResourcesExploiterWithLock.java` | Shared resource with `ReentrantLock` |
| `ThreadedWorkerWithLock.java` | Worker using `ReentrantLock` |
| `Main.java` | Entry point for testing |

## Compile

```bash
# From java/ directory
mkdir -p out
javac -d out src/*.java
```

## Run

```bash
# From java/ directory
java -cp out Main
```

## Run Inside Docker Container

```bash
# From /work inside container
cd java
mkdir -p out
javac -d out src/*.java
java -cp out Main
```

## Check Java Version

```bash
java -version
javac -version
```
