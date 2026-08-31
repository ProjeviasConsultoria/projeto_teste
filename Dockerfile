FROM ghcr.io/maplibre/martin:latest

COPY config.yaml /config.yaml

EXPOSE 10000

ENTRYPOINT ["martin"]

CMD ["--config", "/config.yaml"]
