# Makefile for C pthread exercises
# Run inside Docker container

CC = gcc
CFLAGS = -pthread -Wall -Wextra -g

# All target programs
TARGETS = without-lock naive-lock mutex-lock coarse-locking-bank fine-locking-bank deadlock-bank

.PHONY: all clean

all: $(TARGETS)

without-lock: without-lock.c
	$(CC) $(CFLAGS) -o $@ $<

naive-lock: naive-lock.c
	$(CC) $(CFLAGS) -o $@ $<

mutex-lock: mutex-lock.c
	$(CC) $(CFLAGS) -o $@ $<

coarse-locking-bank: coarse-locking-bank.c
	$(CC) $(CFLAGS) -o $@ $<

fine-locking-bank: fine-locking-bank.c
	$(CC) $(CFLAGS) -o $@ $<

deadlock-bank: deadlock-bank.c
	$(CC) $(CFLAGS) -o $@ $<

clean:
	rm -f $(TARGETS)

# Run all programs
run-all: all
	@echo "=== Running without-lock ===" && ./without-lock
	@echo ""
	@echo "=== Running naive-lock ===" && ./naive-lock
	@echo ""
	@echo "=== Running mutex-lock ===" && ./mutex-lock
	@echo ""
	@echo "=== Running coarse-locking-bank ===" && ./coarse-locking-bank
	@echo ""
	@echo "=== Running fine-locking-bank ===" && ./fine-locking-bank
	@echo ""
	@echo "=== Skipping deadlock-bank (may hang) ==="
