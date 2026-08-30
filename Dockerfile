FROM ghcr.io/maplibre/martin:latest

EXPOSE 10000

ENTRYPOINT ["martin"]
CMD ["--listen-addresses", "0.0.0.0:10000", "--pool-size", "5", "--auto-bounds", "skip", "--cache-size", "0"]
