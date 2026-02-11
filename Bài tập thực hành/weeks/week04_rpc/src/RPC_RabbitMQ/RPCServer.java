import com.rabbitmq.client.*;

import java.io.IOException;
import java.util.concurrent.TimeoutException;

/**
 * RPC Server implementing Fibonacci calculation using RabbitMQ
 * Based on Distributed Systems Chapter 2 - RPC Pattern
 */
public class RPCServer {
    private static final String RPC_QUEUE_NAME = "rpc_queue";

    public static void main(String[] args) {
        ConnectionFactory factory = new ConnectionFactory();
        
        // Get RabbitMQ host from environment variable or use default
        String rabbitHost = System.getenv("RABBITMQ_HOST");
        if (rabbitHost != null && !rabbitHost.isEmpty()) {
            factory.setHost(rabbitHost);
        } else {
            factory.setHost("rabbitmq");
        }

        System.out.println("Attempting to connect to RabbitMQ at: " + factory.getHost());
        
        // Retry connection logic
        Connection connection = null;
        int retries = 0;
        int maxRetries = 10;
        
        while (connection == null && retries < maxRetries) {
            try {
                connection = factory.newConnection();
                System.out.println("✅ Successfully connected to RabbitMQ");
            } catch (IOException | TimeoutException e) {
                retries++;
                System.out.println("⏳ Connection attempt " + retries + "/" + maxRetries + " failed. Retrying in 5 seconds...");
                try {
                    Thread.sleep(5000);
                } catch (InterruptedException ie) {
                    Thread.currentThread().interrupt();
                }
            }
        }

        if (connection == null) {
            System.err.println("❌ Failed to connect to RabbitMQ after " + maxRetries + " attempts");
            System.exit(1);
        }

        try {
            Channel channel = connection.createChannel();
            channel.queueDeclare(RPC_QUEUE_NAME, false, false, false, null);
            channel.queuePurge(RPC_QUEUE_NAME);
            
            channel.basicQos(1);

            System.out.println("🚀 RPC Server is ready. Awaiting RPC requests...");

            DeliverCallback deliverCallback = (consumerTag, delivery) -> {
                AMQP.BasicProperties replyProps = new AMQP.BasicProperties
                        .Builder()
                        .correlationId(delivery.getProperties().getCorrelationId())
                        .build();

                String response = "";
                try {
                    String message = new String(delivery.getBody(), "UTF-8");
                    int n = Integer.parseInt(message);
                    
                    System.out.println("📥 Received request: Fibonacci(" + n + ")");
                    
                    response += fib(n);
                    
                    System.out.println("📤 Sending response: " + response);
                } catch (RuntimeException e) {
                    System.err.println("❌ Error processing request: " + e.toString());
                    response = "Error: " + e.toString();
                } finally {
                    channel.basicPublish("", delivery.getProperties().getReplyTo(), replyProps, response.getBytes("UTF-8"));
                    channel.basicAck(delivery.getEnvelope().getDeliveryTag(), false);
                }
            };

            channel.basicConsume(RPC_QUEUE_NAME, false, deliverCallback, (consumerTag -> {}));
            
            // Keep the server running
            while (true) {
                Thread.sleep(1000);
            }

        } catch (IOException | InterruptedException e) {
            e.printStackTrace();
        }
    }

    /**
     * Calculate Fibonacci number recursively
     * @param n The position in Fibonacci sequence
     * @return The Fibonacci number at position n
     */
    private static int fib(int n) {
        if (n == 0) return 0;
        if (n == 1) return 1;
        return fib(n - 1) + fib(n - 2);
    }
}
