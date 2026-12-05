# Glossary

- **Trace:** the record of one agent run, made of spans.
- **Span:** one timed step, such as a model call or a tool call, with a parent span.
- **OTLP JSON:** the JSON form of an OpenTelemetry trace export.
- **Precision:** of the traces a detector flags, the share that really hold that failure.
- **Recall:** of the traces that hold a failure, the share the detector flags.
- **95% CI:** the Wilson score interval. If the run were repeated many times, about 95% of such intervals would hold the true rate.
- **Held-out seed:** a random seed never used while tuning the thresholds.
- **Critical path:** the chain of spans that set when the trace ended.
- **Development status:** an OpenTelemetry label for conventions that can still change without notice.
