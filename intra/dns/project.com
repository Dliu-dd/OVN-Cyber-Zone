$TTL 600

@   IN  SOA project.com. admin.project.com. 2025040100 3600 1800 604800 86400

@   IN  NS  ns1.project.com.
@   IN  MX  10  mail.project.com.

ns1 IN  A   192.168.0.1
@   IN  A   192.168.0.2
db  IN  A   192.168.0.3
mail    IN  A   192.168.0.4
auth    IN  A   203.66.30.2
www IN  A   203.66.30.3
