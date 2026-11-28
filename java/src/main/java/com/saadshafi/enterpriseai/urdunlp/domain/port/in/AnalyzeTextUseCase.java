package com.saadshafi.enterpriseai.urdunlp.domain.port.in;

import com.saadshafi.enterpriseai.urdunlp.domain.model.TextRequest;
import com.saadshafi.enterpriseai.urdunlp.domain.model.TextResult;

/** Inbound port (driving side): what the outside world can ask this service to do. */
public interface AnalyzeTextUseCase {

    TextResult analyze(TextRequest request);
}
