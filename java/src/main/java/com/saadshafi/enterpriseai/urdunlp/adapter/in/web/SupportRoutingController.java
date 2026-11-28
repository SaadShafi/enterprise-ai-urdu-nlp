package com.saadshafi.enterpriseai.urdunlp.adapter.in.web;

import com.saadshafi.enterpriseai.urdunlp.domain.support.SupportRouter;
import jakarta.validation.Valid;
import jakarta.validation.constraints.DecimalMax;
import jakarta.validation.constraints.DecimalMin;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/v1/texts")
public class SupportRoutingController {

    private final SupportRouter router = new SupportRouter();

    @PostMapping("/route")
    public SupportRouter.Route route(@Valid @RequestBody RouteRequest body) {
        return router.route(body.intent(), body.sentiment(), body.intentConfidence());
    }

    public record RouteRequest(
            @NotBlank @Pattern(regexp = "[a-z_]{1,32}") String intent,
            @NotBlank @Pattern(regexp = "positive|negative|neutral") String sentiment,
            @DecimalMin("0.0") @DecimalMax("1.0") double intentConfidence) {
    }
}
