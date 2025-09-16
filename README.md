# BADS Bike Shop

<!-- TABLE OF CONTENTS -->
<details>
  <summary>Table of Contents</summary>
  <ol>
    <li>
      <a href="#about-the-project">About The Project</a>
      <ul>
        <li><a href="#built-with">Built With</a></li>
      </ul>
    </li>
    <li>
      <a href="#project-structure">Project Structure</a>
      <ul>
        <li><a href="#batch-processing">Batch Processing</a></li>
        <li><a href="#ci/cd-pipelines">CI/CD Pipelines</a></li>
        <li><a href="#stream-processing">Stream Processing</a></li>
      </ul>
    <li><a href="#GCP-Architecture">GCP Architecture</a></li>
    <li><a href="#authors">Authors</a></li>
  </ol>
</details>

## About the project
This project encompasses the development of sophisticated data architecture and processing pipelines for BADS Bike Shop, a fictional entity specializing in bicycle sales and rentals. We've leveraged a dataset, encompassing transactional data from Kaggle, customer data from Mockaroo, and simulated GPS and battery data for rental bikes. Our approach includes two key pipelines: a batch pipeline for analytical insights and a stream pipeline for real-time operational monitoring. We've implemented these using Google Cloud's BigQuery and Dataproc services, creating two dashboards - the BI & KYC Dashboard for customer demographics and the Operations Dashboard for real-time bike tracking.

### Built With
[![Python 3.10](https://img.shields.io/badge/Python-3.10-3776AB)](https://www.python.org/downloads/) [![PySpark 3.3.2](https://img.shields.io/badge/PySpark-3.3.2-377AB)](https://pypi.org/project/pyspark/)

## Project Structure
```angular2html
├───batch
│   ├───cleaned
│   ├───data
│   └───integration
├───pipelines
└───stream
    ├───data
    ├───kafka
    ├───notebooks
    └───producer
```
### Batch Processing
- **Spark Notebooks**: A collection of Jupyter notebooks containing Spark programs for data processing. This includes:
- **Data**: Contains datasets used for completeness.
 
### CI/CD Pipelines
Contains a ci/cd pipeline  that automates the conversion of Jupyter notebooks (.ipynb) into Python scripts (.py) and subsequently uploads them to a cloud repository.

### Stream Processing
- **Data:** Holds datasets that simulate streaming data for completeness and testing purposes.
- **Kafka:** Contains a docker-compose file to set up a Kafka consumer environment.
- **Notebooks:** A Spark program designed to process data incoming from the Kafka stream.
- **Producer:** A Python program that simulates GPS stream data, effectively acting as a stream data producer from a laptop.

## GCP Architecture
![image](https://github.com/RomanNekrasov/assignment-2/assets/33453661/62b1bcdf-ccc6-4c31-84cf-2d6f253f1ddd)

## Slides for demo
[Go to Google Slides](https://docs.google.com/presentation/d/1rgxrXUO0pDZjYASgG3kc2_zxveUTAPg06J0vZ8mNa8Y/edit?usp=sharing).


## Authors
- Andy Huang
- Huub van de Voort 
- Oumaima Lemhour
- Roman Nekrasov
- Tom Teurlings

<!--
TODO: 
- Updating the serving layer with incremental updates of the most recent data only saving the current locations of each 
product
- Setting direct connection between the hot path and the analytics client.
- Set up argparse for jupyter notebooks to get credentials
- Integrate function for parsing GPX into JSON in Pyspark
- Build automatic provisioning of the Stream Pipeline
- Test automatic scaling for Stream Pipeline
=======
-->
