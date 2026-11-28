package com.saadshafi.enterpriseai.urdunlp.domain.model;

import java.util.List;

/** Outcome returned to callers and written to the audit trail. */
public record TextResult(
        String subjectId,
        double score,
        RiskLevel riskLevel,
        List<String> reasons,
        String modelVersion) {

    public TextResult {
        reasons = reasons == null ? List.of() : List.copyOf(reasons);
    }
}
