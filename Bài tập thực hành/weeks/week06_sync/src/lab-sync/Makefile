# Root Makefile for Synchronization Lab
# Provides convenient targets for common operations

.PHONY: docker java-compile java-run c-compile c-clean help

# Default target
help:
	@echo "====================================="
	@echo "   Synchronization Lab - Makefile   "
	@echo "====================================="
	@echo ""
	@echo "Available targets:"
	@echo "  docker        - Build and run Docker container"
	@echo "  java-compile  - Compile Java files (run on host)"
	@echo "  java-run      - Run Java Main class (run on host)"
	@echo "  c-compile     - Compile C files (run in Docker)"
	@echo "  c-clean       - Clean C compiled files"
	@echo "  help          - Show this help message"
	@echo ""
	@echo "Recommended workflow:"
	@echo "  1. make docker   (enter container)"
	@echo "  2. cd c/src && make all"
	@echo "  3. ./mutex-lock"
	@echo ""

# Build and run Docker container
docker:
	@chmod +x docker/run.sh
	@./docker/run.sh

# Compile Java (can run on host macOS)
java-compile:
	@mkdir -p java/out
	@javac -d java/out java/src/*.java
	@echo "Java compilation complete."

# Run Java Main class
java-run: java-compile
	@java -cp java/out Main

# Compile C programs (should be run inside Docker)
c-compile:
	@echo "NOTE: C compilation should be done inside Docker container!"
	@echo "Run 'make docker' first, then 'cd c/src && make all'"

# Clean C compiled files
c-clean:
	@cd c/src && rm -f without-lock naive-lock mutex-lock coarse-locking-bank fine-locking-bank deadlock-bank
	@echo "C binaries cleaned."
