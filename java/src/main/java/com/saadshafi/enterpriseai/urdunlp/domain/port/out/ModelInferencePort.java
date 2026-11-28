package com.saadshafi.enterpriseai.urdunlp.domain.port.out;

import com.saadshafi.enterpriseai.urdunlp.domain.model.Prediction;
import com.saadshafi.enterpriseai.urdunlp.domain.model.TextRequest;

/** Outbound port (driven side): any model runtime (Python service, ONNX, DJL) can implement it. */
@FunctionalInterface
public interface ModelInferencePort {

    Prediction predict(TextRequest request);
}
