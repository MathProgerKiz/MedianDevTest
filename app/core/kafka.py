from faststream.kafka.fastapi import KafkaRouter

from db.schemas import ApplicationCreate


router_kafka = KafkaRouter("localhost:9092")  # lifespan_context=True

@router_kafka.publisher("application_topic")
async def publish_application(application: ApplicationCreate):
    print(f'Заявка {application} упешно записана!!!')
    return application.dict()