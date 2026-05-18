from apps.worker.celery_app import celery_app

@celery_app.task
def ingest_offers_task():
    return {"status": "completed", "ingested": 0}

@celery_app.task
def refresh_card_catalog_task():
    return {"status": "completed", "cards": 0}
