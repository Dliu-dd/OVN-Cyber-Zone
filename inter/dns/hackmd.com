$TTL 600

@   IN  SOA hackmd.com. admin.hackmd.com. 2025040100 3600 1800 604800 86400
@   IN  NS  ns1.hackmd.com.

@   IN  A   99.83.179.177
ns1 IN  A   1.1.1.1
