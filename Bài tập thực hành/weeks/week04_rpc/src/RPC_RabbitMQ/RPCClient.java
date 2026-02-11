import com.rabbitmq.client.*;

import java.io.IOException;
import java.util.UUID;
import java.util.concurrent.ArrayBlockingQueue;
import java.util.concurrent.BlockingQueue;
import java.util.concurrent.TimeoutException;

/**
 * RPC Client for making Fibonacci calculation requests to RPCServer
 * Based on Distributed Systems Chapter 2 - RPC Pattern
 */
public class RPCClient implements AutoCloseable {
    private Connection connection;
    private Channel channel;
    private static final String RPC_QUEUE_NAME = "rpc_queue";

    public RPCClient() throws IOException, TimeoutException {
        ConnectionFactory factory = new ConnectionFactory();
        
        // Get RabbitMQ host from environment variable or use default
        String rabbitHost = System.getenv("RABBITMQ_HOST");
        if (rabbitHost != null && !rabbitHost.isEmpty()) {
            factory.setHost(rabbitHost);
        } else {
            factory.setHost("rabbitmq");
        }

        connection = factory.newConnection();
        channel = connection.createChannel();
    }

    public static void main(String[] args) {
        // Wait for RabbitMQ to be ready
        System.out.println("⏳ Waiting for RabbitMQ to be ready...");
        try {
            Thread.sleep(10000); // Wait 10 seconds for server to start
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }

        try (RPCClient fibonacciRpc = new RPCClient()) {
            System.out.println("✅ RPC Client connected successfully");
            System.out.println("📊 Testing Fibonacci RPC calls:\n");

            // Test multiple Fibonacci numbers
            int[] testNumbers = {0, 1, 5, 10, 15, 20};
            
            for (int n : testNumbers) {
                System.out.println("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━");
                System.out.println("Requesting Fibonacci(" + n + ")");
                String response = fibonacciRpc.call(String.valueOf(n));
                System.out.println("✅ Result: Fibonacci(" + n + ") = " + response);
                System.out.println();
                
                // Small delay between requests
                Thread.sleep(1000);
            }
            
            System.out.println("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━");
            System.out.println("✨ All RPC calls completed successfully!");
            
        } catch (IOException | TimeoutException | InterruptedException e) {
            System.err.println("❌ Error in RPC Client: " + e.getMessage());
            e.printStackTrace();
        }
    }

    /**
     * Make an RPC call to calculate Fibonacci number
     * @param message The number to calculate Fibonacci for
     * @return The Fibonacci result as a string
     */
    public String call(String message) throws IOException, InterruptedException {
        final String corrId = UUID.randomUUID().toString();

        String replyQueueName = channel.queueDeclare().getQueue();
        AMQP.BasicProperties props = new AMQP.BasicProperties
                .Builder()
                .correlationId(corrId)
                .replyTo(replyQueueName)
                .build();

        channel.basicPublish("", RPC_QUEUE_NAME, props, message.getBytes("UTF-8"));

        final BlockingQueue<String> response = new ArrayBlockingQueue<>(1);

        String ctag = channel.basicConsume(replyQueueName, true, (consumerTag, delivery) -> {
            if (delivery.getProperties().getCorrelationId().equals(corrId)) {
                response.offer(new String(delivery.getBody(), "UTF-8"));
            }
        }, consumerTag -> {
        });

        String result = response.take();
        channel.basicCancel(ctag);
        return result;
    }

    public void close() throws IOException {
        connection.close();
    }
}
