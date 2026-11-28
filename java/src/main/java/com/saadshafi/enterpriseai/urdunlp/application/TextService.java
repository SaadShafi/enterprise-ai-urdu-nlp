package com.saadshafi.enterpriseai.urdunlp.application;

import com.saadshafi.enterpriseai.urdunlp.domain.model.Prediction;
import com.saadshafi.enterpriseai.urdunlp.domain.model.TextRequest;
import com.saadshafi.enterpriseai.urdunlp.domain.model.TextResult;
import com.saadshafi.enterpriseai.urdunlp.domain.policy.RiskPolicy;
import com.saadshafi.enterpriseai.urdunlp.domain.port.in.AnalyzeTextUseCase;
import com.saadshafi.enterpriseai.urdunlp.domain.port.out.AuditPort;
import com.saadshafi.enterpriseai.urdunlp.domain.port.out.ModelInferencePort;
import java.util.Objects;

/**
 * Application service (use case). Framework-free: it only knows ports, which keeps it
 * testable without Spring and lets adapters be swapped (Adapter + Strategy patterns).
 */
public final class TextService implements AnalyzeTextUseCase {

    private final ModelInferencePort inference;
    private final AuditPort audit;
    private final RiskPolicy policy;

    public TextService(ModelInferencePort inference, AuditPort audit, RiskPolicy policy) {
        this.inference = Objects.requireNonNull(inference);
        this.audit = Objects.requireNonNull(audit);
        this.policy = Objects.requireNonNull(policy);
    }

    @Override
    public TextResult analyze(TextRequest request) {
        Prediction prediction = inference.predict(request);
        TextResult result = new TextResult(
                request.subjectId(),
                prediction.score(),
                policy.classify(prediction.score()),
                prediction.reasons(),
                prediction.modelVersion());
        audit.record(request, result);
        return result;
    }
}
