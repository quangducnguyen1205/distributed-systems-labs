#include <stdio.h>
#include <stdlib.h>
#include <pthread.h>
#include <stdint.h>
#include <time.h>

#define INIT_BALANCE 1000

static long balance = INIT_BALANCE;
static long credits = 0;
static long debits  = 0;

// Fine-grained locks: separate locks for separate shared variables
static pthread_mutex_t bal_lock = PTHREAD_MUTEX_INITIALIZER;
static pthread_mutex_t cr_lock  = PTHREAD_MUTEX_INITIALIZER;
static pthread_mutex_t db_lock  = PTHREAD_MUTEX_INITIALIZER;

typedef struct {
    long n_ops;
    unsigned int seed;
} worker_arg_t;

static void do_one_transaction(unsigned int *seed) {
    if ((rand_r(seed) & 1) == 0) {
        // credit: protect credits and balance separately
        pthread_mutex_lock(&cr_lock);
        credits++;
        pthread_mutex_unlock(&cr_lock);

        pthread_mutex_lock(&bal_lock);
        balance++;
        pthread_mutex_unlock(&bal_lock);
    } else {
        // debit: protect debits and balance separately
        pthread_mutex_lock(&db_lock);
        debits++;
        pthread_mutex_unlock(&db_lock);

        pthread_mutex_lock(&bal_lock);
        balance--;
        pthread_mutex_unlock(&bal_lock);
    }
}

void* worker(void* arg) {
    worker_arg_t* a = (worker_arg_t*)arg;
    for (long i = 0; i < a->n_ops; i++) {
        do_one_transaction(&a->seed);
    }
    return NULL;
}

int main(int argc, char* argv[]) {
    long num_trans = 100000;
    long n_threads = 100;

    if (argc >= 3) {
        num_trans = atol(argv[1]);
        n_threads = atol(argv[2]);
    } else {
        printf("Usage: %s <NUM_TRANS> <N_THREADS> (using defaults %ld %ld)\n",
               argv[0], num_trans, n_threads);
    }

    pthread_t* tids = malloc(sizeof(pthread_t) * (size_t)n_threads);
    worker_arg_t* args = malloc(sizeof(worker_arg_t) * (size_t)n_threads);

    long base = num_trans / n_threads;
    long rem  = num_trans % n_threads;

    for (long t = 0; t < n_threads; t++) {
        args[t].n_ops = base + (t < rem ? 1 : 0);
        args[t].seed  = (unsigned int)time(NULL) ^ (unsigned int)(t * 2654435761u);
        pthread_create(&tids[t], NULL, worker, &args[t]);
    }
    for (long t = 0; t < n_threads; t++) pthread_join(tids[t], NULL);

    long expected = INIT_BALANCE + credits - debits;

    printf("INIT_BALANCE=%d\n", INIT_BALANCE);
    printf("Credits=%ld  Debits=%ld\n", credits, debits);
    printf("Balance=%ld\n", balance);
    printf("ExpectedBalance(INIT+Credits-Debits)=%ld\n", expected);

    free(tids);
    free(args);
    return 0;
}
