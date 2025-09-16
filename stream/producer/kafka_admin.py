from kafka.admin import KafkaAdminClient, NewTopic


def delete_topics(admin):
    admin.delete_topics(topics=['trackerpoint'])


def create_topics(admin, topic_list):
    admin.create_topics(new_topics=topic_list, validate_only=False)


if __name__ == '__main__':
    admin_client = KafkaAdminClient(bootstrap_servers="35.222.94.161:9092",
                                    client_id='bikeshop')  # use your VM's external IP Here!
    topic_list = [NewTopic(name="trackerpoint", num_partitions=1, replication_factor=1)]
    create_topics(admin_client, topic_list)
    # delete_topics(admin_client)
