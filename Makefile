IMAGE_NAME := adk-tw-ev-charging
PORT := 8000

.PHONY: all build run dev clean

all: build

build:
	docker build -t $(IMAGE_NAME) .

run:
	docker run --rm -p $(PORT):$(PORT) --env-file .env $(IMAGE_NAME)

dev:
	adk web . --reload_agents

clean:
	docker rmi $(IMAGE_NAME) || true
