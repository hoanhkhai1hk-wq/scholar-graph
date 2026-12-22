"""Anonymous TLS probe only. No secrets and no model generation."""
from evaluate import first,HERE
if not first.probe(HERE/('integration-probe-'+first.now().replace(':','-')+'.json'),False):
    raise SystemExit('No verified direct connection')
