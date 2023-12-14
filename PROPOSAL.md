### How this app should be configured/deployed in production

This app is intended to be deployed in a Kubernetes cluster, but in order to do so, we have to take into account the following items:

* Use a managed Redis instance: If you deploy your databases in your cluster, you have to configure all the volume-related Kubernetes objects like volumes, persistent volume claims, backup cron jobs... If you have any problems with your cluster, you can lose data and will use node resources. So, the best practice is to purchase a Redis cluster from your cloud provider, like ElastiCache in AWS.
* NucliaDB configuration: Like Redis, it is not a good practice to roll your databases inside your cluster. The best thing to do is to host it in any cloud provider like GCP or AWS with appropriate settings for production, including connection pooling, authentication, and encryption.
  * Configure the related resources for this database like RDS/S3 in AWS.
* Services: Separate each part into different Dockerfiles. This project deploys all the services (REST API, worker, and monitor) with the same image, but that is not efficient due to heavyweight dependencies like torch. Once you have your Dockerfiles separated, you can:
  * Use different resources for the worker and the REST API with their own Kubernetes services and related objects.
  * Create rules at the load balancer level (or put them behind a proxy like Nginx) that forward the requests to the correct services. In this case, just use the worker service to index documents and the REST API one for the others.
  * If you have your worker/REST services separated, you can scale them using different approaches. I think scaling task-wise with KEDA for the workers and using plain resource autoscaler for the REST API is the best approach because every service will need different scaling solutions.
  * Configure ``BACKEND_CORS_ORIGINS`` to only allow request with controlled origins.
  * Do not expose service Swagger UI settings the ``OPENAPI_URL`` environment variable to an empty string.
* Deploy a dedicated flower monitor instance: Install a flower monitor in a separate deployment in your cluster and configure all your workers to use the same broker so that you can monitor all the tasks in one place.
* Load tests: Use [Locust](https://locust.io/) to conduct some kind of load testing on your services to estimate the best values for the resources/limits configurations and what kind of resource (CPU/RAM/jobs) you want to monitor to fire up the HPA/ScaledObject for the REST/worker services.
* Cache your Docker images in production with the `imagePullPolicy` property so that if you roll out your services, you avoid pulling the same image twice.

### How do we know the app is healthy?

* There is a `health-check` endpoint that can be used for monitoring the service. Also, you can configure health checks in your LB like the [AWS LB controller](https://kubernetes-sigs.github.io/aws-load-balancer-controller/v2.1/guide/ingress/annotations/#health-check). If you're hosted in AWS, you can use CloudWatch alarms to fire some kind of alerts if your service is not working as expected or offline.
* If you want a more fine-grained health check, you can add a "readiness" check for the external resources like a GET request to the NucliaDB instance or other external services.

### What kind of alerts might be useful in production?

* Use CloudWatch (or some service like that) to monitor using health checks. If there is some service that fails, you can make a phone call with [Twilio](https://www.twilio.com/docs/voice/tutorials/how-to-make-outbound-phone-calls/python) to someone, send an email, a Telegram message, or any other kind of means you may need.
* Set up Sentry for unexpected errors: Make sure you have your Sentry instance outside your cluster so that if there is any kind of issue, you can monitor what's happening. You can use a [self-hosted](https://github.com/getsentry/self-hosted) solution on an AWS EC2 instance and add it to the FastAPI services like this:

```bash
pip install --upgrade 'sentry-sdk[fastapi]'
```

```python
import os

SENTRY_DSN: str | None = os.environ.get('SENTRY_DSN', None)
SENTRY_ENVIRONMENT: str | None = os.environ.get('SENTRY_ENVIRONMENT', None)

if SENTRY_DSN is not None and SENTRY_ENVIRONMENT is not None:
    import sentry_sdk
    sentry_sdk.init(
        dsn=SENTRY_DSN,
        environment=SENTRY_ENVIRONMENT,
        traces_sample_rate=1.0,  # You may change this to not log everything
    )
```

* Also, you can set up Sentry to create some kind of Slack/JIRA alerts to create automatic tickets to have one place to check the unexpected issues.
* Install the [Prometheus/Grafana](https://prometheus.io/docs/visualization/grafana/) stack with Helm in your cluster and add some kind of dashboards to see the resources usage.
* Use [Loki](https://github.com/grafana/loki) for distributed application logs.

### Any known bottlenecks to watch out for?

* The vector encoding is an expensive operation and may be a good idea to cache the results using Redis or some other kind of service to avoid recalculations for the same sentences. Also, you can cache other operations to avoid making the same queries more than once and save resources.
* Database: If you're using an AWS-backed NucliaDB config and you have a lot of I/O ops, maybe your instance won't scale the traffic. With Aurora RDS, you can hot swap instances and be able to process more operations.
* Nodes: If your deployment needs to allocate a lot of resources and your Kubernetes nodes configuration uses small instances, if you scale up, you may need more replicas. The daemon will attach a new node, and this can lead to refused requests. Make sure your nodes can hold enough service replicas to avoid this.
