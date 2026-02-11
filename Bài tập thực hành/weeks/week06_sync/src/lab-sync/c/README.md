# C pthread Synchronization Exercises

This folder contains C pthread exercises demonstrating:
- Race conditions (no locking)
- Naive locking (broken approach)
- Proper mutex synchronization
- Coarse-grained vs fine-grained locking
- Deadlock scenarios

## ⚠️ Important

These programs **must be compiled and run inside the Docker container** to ensure Linux + gcc compatibility.

## Files

| File | Description |
|------|-------------|
| `without-lock.c` | Race conditions without any locking |
| `naive-lock.c` | Broken flag-based locking attempt |
| `mutex-lock.c` | Proper pthread_mutex usage |
| `coarse-locking-bank.c` | Bank with single global lock |
| `fine-locking-bank.c` | Bank with per-account locks |
| `deadlock-bank.c` | Deadlock demonstration |

## Compile (Inside Docker Container)

```bash
# Navigate to c/src directory
cd /work/c/src

# Compile individual programs
gcc -pthread -o without-lock without-lock.c
gcc -pthread -o naive-lock naive-lock.c
gcc -pthread -o mutex-lock mutex-lock.c
gcc -pthread -o coarse-locking-bank coarse-locking-bank.c
gcc -pthread -o fine-locking-bank fine-locking-bank.c
gcc -pthread -o deadlock-bank deadlock-bank.c
```

## Compile All (Using Makefile)

```bash
cd /work/c/src
make all
```

## Run (Inside Docker Container)

```bash
# Run individual programs
./without-lock
./naive-lock
./mutex-lock
./coarse-locking-bank
./fine-locking-bank
./deadlock-bank   # WARNING: May hang!
```

## Timing Execution

```bash
# Use 'time' command to measure execution
time ./mutex-lock
```

## Check GCC Version

```bash
gcc --version
```

## Clean Compiled Files

```bash
make clean
# or manually
rm -f without-lock naive-lock mutex-lock coarse-locking-bank fine-locking-bank deadlock-bank
```
