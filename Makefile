# local
docker_build_local:
	docker build -t ${DOCKER_IMAGE_NAME}:local .

docker_run_local:
	docker run --rm -p 8111:8080 ${DOCKER_IMAGE_NAME}:local

docker_interactive:
	docker run --rm -it ${DOCKER_IMAGE_NAME}:local bash

# google cloud
docker_build:
	docker build --platform linux/amd64 -t ${GAR_IMAGE_NAME}:${DOCKER_IMAGE_VERSION} .

docker_push:
	docker push ${GAR_IMAGE_NAME}:${DOCKER_IMAGE_VERSION}

docker_deploy:
	gcloud run deploy ${DOCKER_IMAGE_NAME} --image ${GAR_IMAGE_NAME}:${DOCKER_IMAGE_VERSION} --region ${GCP_REGION} --allow-unauthenticated
