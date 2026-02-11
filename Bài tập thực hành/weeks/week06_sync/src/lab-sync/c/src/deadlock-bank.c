#include <stdio.h>
#include <stdlib.h>
#include <pthread.h>
#include <unistd.h>

static pthread_mutex_t lockA = PTHREAD_MUTEX_INITIALIZER;
static pthread_mutex_t lockB = PTHREAD_MUTEX_INITIALIZER;

void* t1(void* arg) {
    (void)arg;
    while (1) {
        pthread_mutex_lock(&lockA);
        usleep(1000); // small delay to increase deadlock chance
        pthread_mutex_lock(&lockB);

        // critical section (dummy)
        pthread_mutex_unlock(&lockB);
        pthread_mutex_unlock(&lockA);
    }
    return NULL;
}

void* t2(void* arg) {
    (void)arg;
    while (1) {
        pthread_mutex_lock(&lockB);
        usleep(1000);
        pthread_mutex_lock(&lockA);

        // critical section (dummy)
        pthread_mutex_unlock(&lockA);
        pthread_mutex_unlock(&lockB);
    }
    return NULL;
}

int main() {
    pthread_t a, b;
    pthread_create(&a, NULL, t1, NULL);
    pthread_create(&b, NULL, t2, NULL);

    // wait forever (if deadlocked, program will appear hung)
    pthread_join(a, NULL);
    pthread_join(b, NULL);
    return 0;
}
