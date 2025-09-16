FROM python:3.8-slim
WORKDIR /data
COPY ci_cd_pipelines/convert_ipynbs.sh batch stream ./
RUN pip install --no-cache-dir jupyter
CMD ["bash", "ci_cd_pipelines/convert_ipynbs.sh"]
