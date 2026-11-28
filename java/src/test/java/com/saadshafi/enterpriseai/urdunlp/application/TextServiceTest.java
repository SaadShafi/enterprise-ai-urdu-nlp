package com.saadshafi.enterpriseai.urdunlp.application;

import static org.assertj.core.api.Assertions.assertThat;

import com.saadshafi.enterpriseai.urdunlp.domain.model.Prediction;
import com.saadshafi.enterpriseai.urdunlp.domain.model.RiskLevel;
import com.saadshafi.enterpriseai.urdunlp.domain.model.TextRequest;
import com.saadshafi.enterpriseai.urdunlp.domain.model.TextResult;
import com.saadshafi.enterpriseai.urdunlp.domain.policy.RiskPolicy;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import org.junit.jupiter.api.Test;

class TextServiceTest {

    private final List<TextResult> audited = new ArrayList<>();

    private TextService serviceReturning(double score) {
        return new TextService(
                request -> new Prediction(score, List.of("feature_a"), "test-1"),
                (request, result) -> audited.add(result),
                new RiskPolicy(0.5, 0.8));
    }

    @Test
    void classifiesHighScoresAsHighRiskAndAuditsTheDecision() {
        TextResult result = serviceReturning(0.93).analyze(new TextRequest("abc-123", Map.of("amount", 950.0)));

        assertThat(result.riskLevel()).isEqualTo(RiskLevel.HIGH);
        assertThat(result.modelVersion()).isEqualTo("test-1");
        assertThat(audited).containsExactly(result);
    }

    @Test
    void classifiesLowScoresAsLowRisk() {
        TextResult result = serviceReturning(0.1).analyze(new TextRequest("abc-123", Map.of()));

        assertThat(result.riskLevel()).isEqualTo(RiskLevel.LOW);
    }
}
