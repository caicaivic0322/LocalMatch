from __future__ import annotations

import logging

from loguru import logger

from app.core.config import settings


LOG_LEVEL = logging.INFO


def setup_observability() -> None:
    logging.basicConfig(level=LOG_LEVEL, format="%(asctime)s %(levelname)s %(name)s %(message)s")
    logger.remove()
    logger.add(
        sink=lambda msg: logging.getLogger("localmatch").log(LOG_LEVEL, msg.strip()),
        serialize=True,
    )

    if settings.otel_exporter_otlp_endpoint:
        from opentelemetry import trace
        from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
        from opentelemetry.sdk.resources import Resource
        from opentelemetry.sdk.trace import TracerProvider
        from opentelemetry.sdk.trace.export import BatchSpanProcessor

        resource = Resource.create({"service.name": settings.app_name})
        provider = TracerProvider(resource=resource)
        processor = BatchSpanProcessor(OTLPSpanExporter(endpoint=settings.otel_exporter_otlp_endpoint))
        provider.add_span_processor(processor)
        trace.set_tracer_provider(provider)
