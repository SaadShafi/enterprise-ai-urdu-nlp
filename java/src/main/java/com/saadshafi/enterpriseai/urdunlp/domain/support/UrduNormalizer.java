package com.saadshafi.enterpriseai.urdunlp.domain.support;

import java.text.Normalizer;

/** Same normalisation rules as the Python service, for JVM-side search and matching. */
public final class UrduNormalizer {

    private UrduNormalizer() {
    }

    public static String normalize(String text) {
        String nfc = Normalizer.normalize(text, Normalizer.Form.NFC);
        StringBuilder out = new StringBuilder(nfc.length());
        for (int i = 0; i < nfc.length(); i++) {
            char c = nfc.charAt(i);
            if ((c >= '\u064B' && c <= '\u0652') || c == '\u0670' || c == '\u0640') {
                continue; // diacritics and tatweel
            }
            out.append(switch (c) {
                case '\u064A', '\u0649' -> '\u06CC';
                case '\u0643' -> '\u06A9';
                case '\u0647' -> '\u06C1';
                default -> {
                    if (c >= '\u06F0' && c <= '\u06F9') {
                        yield (char) ('0' + (c - '\u06F0'));
                    }
                    if (c >= '\u0660' && c <= '\u0669') {
                        yield (char) ('0' + (c - '\u0660'));
                    }
                    yield c;
                }
            });
        }
        return out.toString().replaceAll("\\s+", " ").trim();
    }
}
