package com.saadshafi.enterpriseai.urdunlp.domain.port.out;

import com.saadshafi.enterpriseai.urdunlp.domain.model.TextRequest;
import com.saadshafi.enterpriseai.urdunlp.domain.model.TextResult;

/** Outbound port for the audit trail (log, database or event store). */
@FunctionalInterface
public interface AuditPort {

    void record(TextRequest request, TextResult result);
}
