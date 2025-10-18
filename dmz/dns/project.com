$TTL 600

@   IN  SOA project.com. admin.project.com. 2025040100 3600 1800 604800 86400

@   IN  NS  ns1.project.com.

ns1 IN  A   203.66.30.1
auth    IN  A   203.66.30.2
www IN  A   203.66.30.3
