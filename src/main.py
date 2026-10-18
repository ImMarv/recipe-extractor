"""
Recipe Extractor - Main entry point
"""

import json
from typing import Annotated

import typer
from rich import print

from src.cli.normalizer_enum import NormalizerEnum
from src.cli.scraper_enum import ScraperEnum
from src.modules.intake.service import IntakeService
from src.modules.normalization.service import NormalizerService
from src.modules.pipeline.pipeline_service import PipelineService

from .cli.factories import build_normalizer, build_scraper

app = typer.Typer()


def build_pipeline_service(
    scraper: ScraperEnum, normalizer: NormalizerEnum
) -> PipelineService:
    """Builds and returns a PipelineService instance with its dependencies."""
    intake_service = IntakeService(
        audio_scraper=build_scraper(scraper)
    )  # Replace None with an actual BaseScraper instance
    normalizer_service = NormalizerService(
        normalizer=build_normalizer(normalizer)
    )  # Replace None with an actual Normalizer instance
    return PipelineService(
        intake_service=intake_service, normalizer_service=normalizer_service
    )


@app.command()
def take_recipe(
    url: str,
    scraper: Annotated[
        ScraperEnum, typer.Option(help="Choose the scraper to use.")
    ] = ScraperEnum.YTDLP,
    normalizer: Annotated[
        NormalizerEnum, typer.Option(help="Choose the normalizer to use.")
    ] = NormalizerEnum.OLLAMA,
):
    typer.echo(
        f"Processing URL: {url} with scraper: {scraper.value} and normalizer: {normalizer.value}"
    )
    pipeline_service = build_pipeline_service(scraper, normalizer)
    result = pipeline_service.init_intake_pipeline(url)

    print(json.dumps(result, indent=4))
    typer.echo("Recipe extraction completed successfully.")


if __name__ == "__main__":
    app()
