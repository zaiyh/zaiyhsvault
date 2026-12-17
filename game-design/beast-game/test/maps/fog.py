"""Thick night fog on the island's Day Sequence device: you only see the stop you are in. python fog.py <density> [opacity]"""
import sys
from ue import *
CD = "CreativeDeviceTools.CreativeDeviceSubsystem"
a = t(LEVEL, "FindActors", {"filter": {"name": "Day Sequence"}})[0][0]["actorPath"]
for n, v in (("FogDensity", sys.argv[1]), ("FogMaxOpacity", sys.argv[2] if len(sys.argv) > 2 else "1.0"), ("SecondaryFogDensity", sys.argv[1]),
             ("FogColor", "(R=0.10,G=0.12,B=0.17,A=1.0)"), ("FogDirectionalInscatteringColor", "(R=0.12,G=0.12,B=0.15,A=1.0)")):
    t(CD, "SetClassicDeviceOption", {"devicePath": a, "optionName": n, "value": v})
t(LEVEL, "SaveActor", {"actor": {"refPath": a}}); print("fog", sys.argv[1:])
