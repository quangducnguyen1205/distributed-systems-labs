#include <time.h>
#include <stdio.h>
#include <pthread.h>

int shared = 0;

void *fun(void *arg) {
    time_t start = time(NULL);
    time_t end = start + 5; // run for 5 seconds

    while (time(NULL) < end) {
        shared++;
    }
    return NULL;
}

int main() {
    pthread_t thread_id;
    pthread_create(&thread_id, NULL, fun, NULL);
    pthread_join(thread_id, NULL);
    printf("shared: %d\n", shared);
    return 0;
}
