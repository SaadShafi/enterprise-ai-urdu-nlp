package com.saadshafi.enterpriseai.urdunlp;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.context.properties.ConfigurationPropertiesScan;

/**
 * Entry point of the Urdu / Roman-Urdu NLP enterprise service.
 *
 * <p>Hexagonal architecture: {@code domain} (pure Java), {@code application} (use cases)
 * and {@code adapter} (web, ML client, audit), wired together in {@code config}.
 */
@SpringBootApplication
@ConfigurationPropertiesScan
public class TextApplication {

    public static void main(String[] args) {
        SpringApplication.run(TextApplication.class, args);
    }
}
