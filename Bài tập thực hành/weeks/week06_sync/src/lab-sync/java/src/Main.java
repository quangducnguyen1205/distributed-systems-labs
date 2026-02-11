public class Main {

    private static void runNoSync() throws InterruptedException {
        ResourcesExploiter r = new ResourcesExploiter(0);

        Thread t1 = new ThreadedWorkerWithoutSync(r);
        Thread t2 = new ThreadedWorkerWithoutSync(r);
        Thread t3 = new ThreadedWorkerWithoutSync(r);

        t1.start(); t2.start(); t3.start();
        t1.join(); t2.join(); t3.join();

        System.out.println("[NO_SYNC] Expected=3000, Actual=" + r.getRsc());
    }

    private static void runSync() throws InterruptedException {
        ResourcesExploiter r = new ResourcesExploiter(0);

        Thread t1 = new ThreadedWorkerWithSync(r);
        Thread t2 = new ThreadedWorkerWithSync(r);
        Thread t3 = new ThreadedWorkerWithSync(r);

        t1.start(); t2.start(); t3.start();
        t1.join(); t2.join(); t3.join();

        System.out.println("[SYNC] Expected=3000, Actual=" + r.getRsc());
    }

    private static void runLock() throws InterruptedException {
        ResourcesExploiterWithLock r = new ResourcesExploiterWithLock(0);

        Thread t1 = new ThreadedWorkerWithLock(r);
        Thread t2 = new ThreadedWorkerWithLock(r);
        Thread t3 = new ThreadedWorkerWithLock(r);

        t1.start(); t2.start(); t3.start();
        t1.join(); t2.join(); t3.join();

        System.out.println("[LOCK] Expected=3000, Actual=" + r.getRsc());
    }

    public static void main(String[] args) throws Exception {
        String mode = (args.length == 0) ? "all" : args[0].toLowerCase();

        switch (mode) {
            case "nosync":
                runNoSync();
                break;
            case "sync":
                runSync();
                break;
            case "lock":
                runLock();
                break;
            case "all":
            default:
                runNoSync();
                runSync();
                runLock();
        }
    }
}