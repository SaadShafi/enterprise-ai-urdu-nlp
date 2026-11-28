package com.saadshafi.enterpriseai.urdunlp.domain.support;

import java.util.Map;

/** Routes an analysed customer message to a support queue with a priority. */
public final class SupportRouter {

    public enum Priority { LOW, NORMAL, HIGH, URGENT }

    public record Route(String queue, Priority priority, boolean escalated) {
    }

    private static final Map<String, String> QUEUES = Map.of(
            "card_block", "cards-security",
            "complaint", "customer-care",
            "transfer", "payments",
            "balance", "self-service",
            "greeting", "self-service");

    public Route route(String intent, String sentiment, double intentConfidence) {
        if (intentConfidence < 0 || intentConfidence > 1) {
            throw new IllegalArgumentException("confidence must be within [0, 1]");
        }
        if (intentConfidence < 0.4) {
            return new Route("human-triage", Priority.NORMAL, false);
        }
        String queue = QUEUES.getOrDefault(intent, "human-triage");
        boolean negative = "negative".equals(sentiment);
        Priority priority = switch (intent) {
            case "card_block" -> Priority.URGENT;
            case "complaint" -> negative ? Priority.HIGH : Priority.NORMAL;
            case "transfer" -> negative ? Priority.HIGH : Priority.NORMAL;
            default -> Priority.LOW;
        };
        boolean escalated = negative && priority.compareTo(Priority.HIGH) >= 0;
        return new Route(queue, priority, escalated);
    }
}
