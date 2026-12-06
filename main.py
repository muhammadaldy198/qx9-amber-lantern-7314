#
import os
from json import*
y=os.listdir('/input')[0]
vars().update(load(open('/input/'+y)))
dump(dict(reply='-'.join([name,'vent nap','yay safe game hug alone hype'.split()[ord(mood[0])%8]]+[line for line in history if line>'n'and sum(line in message.split()for line in line.split()if line[2:])for line in line.split()if line.lower()!=line]),remember=[message]),open('/output/'+y[:-2]+'out','w'))