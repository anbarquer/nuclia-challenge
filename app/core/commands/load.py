# -*- coding: utf-8 -*-

import time

import typer
from datasets import load_dataset
from sentence_transformers import SentenceTransformer

from app.core.commands import run_async, logger, measure
from app.core.config import settings
from app.infra.sdk.nucliadb import async_nuclia_kb_ctx

app = typer.Typer()


def extract_dataset_info(
    sample_size: int
) -> tuple:
    """ Extract a sample from the dataset and load all the information into the challenge knowledge box """

    data = load_dataset(settings.NUCLIADB_CHALLENGE_DATASET, 'train')
    sample = data['train'].shuffle(seed=settings.NUCLIADB_DATA_SEED).select(range(sample_size))
    for idx, row in enumerate(sample):
        if idx % 5 == 0 and idx != 0:
            # For some reason the database throws a timeout error if we sent a lot of documents so we're
            # waiting every 5 items to avoid that
            logger.info(
                'There are %s items already sent into the processing queue. Please wait...'
                % idx)
            time.sleep(10)
        yield row['text'], row['label']


@app.command()
@measure
@run_async
async def load_challenge_data(
    size: int = typer.Option(default=20, min=10, max=5000, help='Sample data to load into NucliaDB'),
) -> None:
    """ Load challenge data from HuggingFace dataset library """

    logger.info('Loading a %s row sample from %s dataset... ' % (size, settings.NUCLIADB_CHALLENGE_DATASET))
    encoder = SentenceTransformer(settings.NUCLIADB_SENTENCE_TRANSFORMER_MODEL)
    settings.NUCLIADB_BASE_URL = 'http://0.0.0.0:8080'  # Workaround. Use localhost base url instead of compose dns

    async with async_nuclia_kb_ctx() as nuclia_kb:
        for text, label in extract_dataset_info(
            sample_size=size
        ):
            await nuclia_kb.async_upload(
                text=text,
                labels=f'nuclia-code-testing/{label}',
                vectors={
                    settings.NUCLIADB_SENTENCE_TRANSFORMER_MODEL: encoder.encode([text])[0]
                }
            )

    logger.info(
        'Knowledge box created and loaded with sample data. UUID: %s - slug: %s' % (
            nuclia_kb.id, settings.NUCLIADB_KB_DEFAULT_NAME
        )
    )
