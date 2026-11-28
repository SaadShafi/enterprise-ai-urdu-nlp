package com.saadshafi.enterpriseai.urdunlp.domain.support;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

class SupportTest {

    private final SupportRouter router = new SupportRouter();

    @Test
    void stolenCardIsUrgent() {
        var route = router.route("card_block", "negative", 0.9);
        assertThat(route.queue()).isEqualTo("cards-security");
        assertThat(route.priority()).isEqualTo(SupportRouter.Priority.URGENT);
        assertThat(route.escalated()).isTrue();
    }

    @Test
    void lowConfidenceGoesToHumans() {
        assertThat(router.route("balance", "neutral", 0.2).queue()).isEqualTo("human-triage");
    }

    @Test
    void normalizesArabicVariantsAndDigits() {
        assertThat(UrduNormalizer.normalize("\u0643\u064A\u0627\u064E  \u06F1\u06F2"))
                .isEqualTo("\u06A9\u06CC\u0627 12");
    }
}
