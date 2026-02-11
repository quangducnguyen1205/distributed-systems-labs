# Synchronization Lab (Bài tập đồng bộ hóa)

A complete lab environment for learning thread synchronization in **Java** and **C (pthreads)**.

## 📁 Project Structure

```
lab-sync/
├── README.md              # This file
├── Makefile               # Root makefile with helper commands
├── docker/
│   ├── Dockerfile         # Ubuntu 22.04 + gcc + Java 17
│   └── run.sh             # Script to build/run container
├── java/
│   ├── README.md          # Java-specific instructions
│   └── src/
│       ├── Main.java
│       ├── ResourcesExploiter.java
│       ├── ResourcesExploiterWithLock.java
│       ├── ThreadedWorkerWithLock.java
│       ├── ThreadedWorkerWithSync.java
│       └── ThreadedWorkerWithoutSync.java
├── c/
│   ├── README.md          # C-specific instructions
│   └── src/
│       ├── Makefile
│       ├── without-lock.c
│       ├── naive-lock.c
│       ├── mutex-lock.c
│       ├── coarse-locking-bank.c
│       ├── fine-locking-bank.c
│       └── deadlock-bank.c
└── .vscode/
    └── tasks.json         # VS Code build tasks
```

## 🚀 Quick Start

### Prerequisites

- **macOS** with Terminal
- **Docker Desktop** installed and running
- **Java 17+** (for running Java on host, optional)

### Step 1: Start Docker Container

```bash
cd lab-sync

# Make the run script executable
chmod +x docker/run.sh

# Build image and start container
./docker/run.sh
```

This will:
- Build the `sync-lab` Docker image (Ubuntu 22.04 + gcc + Java 17)
- Start an interactive container with your lab files mounted at `/work`

### Step 2: Verify Environment (Inside Container)

```bash
# Check GCC version
gcc --version

# Check Java version
java -version

# List lab files
ls -la
```

---

## ☕ Java Exercises

Java can be compiled/run either **on macOS** or **inside Docker**.

### Compile & Run (macOS)

```bash
cd lab-sync/java
mkdir -p out
javac -d out src/*.java
java -cp out Main
```

### Compile & Run (Docker)

```bash
# Inside container
cd /work/java
mkdir -p out
javac -d out src/*.java
java -cp out Main
```

### Java Files

| File | Description |
|------|-------------|
| `ResourcesExploiter.java` | Shared resource (no sync) |
| `ThreadedWorkerWithoutSync.java` | Race condition demo |
| `ThreadedWorkerWithSync.java` | `synchronized` keyword |
| `ResourcesExploiterWithLock.java` | ReentrantLock resource |
| `ThreadedWorkerWithLock.java` | ReentrantLock worker |
| `Main.java` | Entry point |

---

## 🔧 C/pthreads Exercises

⚠️ **C programs MUST be compiled inside the Docker container** for Linux + gcc compatibility.

### Compile & Run (Docker Only)

```bash
# Inside container
cd /work/c/src

# Compile all programs
make all

# Run individual programs
./without-lock
./naive-lock
./mutex-lock
./coarse-locking-bank
./fine-locking-bank
./deadlock-bank   # WARNING: May hang!
```

### Compile Individual Program

```bash
gcc -pthread -o mutex-lock mutex-lock.c
```

### C Files

| File | Description |
|------|-------------|
| `without-lock.c` | No synchronization (race conditions) |
| `naive-lock.c` | Broken flag-based locking |
| `mutex-lock.c` | Proper pthread_mutex usage |
| `coarse-locking-bank.c` | Bank with global lock |
| `fine-locking-bank.c` | Bank with per-account locks |
| `deadlock-bank.c` | Deadlock demonstration |

---

## 📋 Command Reference

### Docker Commands

```bash
# Build and run container
./docker/run.sh

# Or manually:
docker build -t sync-lab docker/
docker run -it --rm -v "$(pwd):/work" -w /work sync-lab
```

### Using Root Makefile

```bash
make help          # Show available commands
make docker        # Build and run Docker container
make java-compile  # Compile Java files
make java-run      # Compile and run Java
make c-clean       # Clean C binaries
```

### Version Checks

```bash
# Inside Docker container
gcc --version
java -version
make --version
```

---

## 🧪 Lab Exercises

### Exercise 1: Race Conditions
1. Implement counter increment in `without-lock.c`
2. Run with multiple threads
3. Observe incorrect counter values

### Exercise 2: Naive Locking
1. Implement flag-based lock in `naive-lock.c`
2. Observe it still fails under contention

### Exercise 3: Proper Mutex
1. Implement pthread_mutex in `mutex-lock.c`
2. Verify correct counter values

### Exercise 4: Bank Simulation
1. Implement `coarse-locking-bank.c`
2. Implement `fine-locking-bank.c`
3. Compare performance

### Exercise 5: Deadlock
1. Implement `deadlock-bank.c`
2. Observe the program hanging
3. Fix by using consistent lock ordering

---

## 🔍 Troubleshooting

### Docker not starting?
```bash
# Check Docker is running
docker info

# Restart Docker Desktop if needed
```

### Permission denied on run.sh?
```bash
chmod +x docker/run.sh
```

### Java not found on macOS?
```bash
# Install via Homebrew
brew install openjdk@17

# Or use Java inside Docker container
```

---

## 📚 Resources

- [POSIX Threads Programming](https://computing.llnl.gov/tutorials/pthreads/)
- [Java Concurrency in Practice](https://jcip.net/)
- [pthread_mutex_lock man page](https://man7.org/linux/man-pages/man3/pthread_mutex_lock.3p.html)
