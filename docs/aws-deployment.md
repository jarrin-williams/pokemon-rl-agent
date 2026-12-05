# Running a Pokemon experiment on AWS

## Purpose

	Deploy a Pokemon Showdown experiment on AWS EC2, save battle records and
settings in a private S3 bucket, and then retrieve battle records for anaylysis
locally. A successful deployment completes the requested battles, with the 
desired agents and number of battles, stores the matching CSV and JSON files
and allows the results to be analyzed and downloaded after the instance is 
stopped.

## Architecture
	A single AWS EC2 instance runs botht eh Python battling agents and also
the Pokemon Showdown server. An SSH connection from my Mac provides terminal
access to install dependencies, clones the git repository, and runs the
experiments. The agents connect to the showdown server through localhost and
binds to 127.0.0.1 which allows communication within the instance without
exposing the port to the internet.  

	The battle runner then saves the records as .csv files and the
experiment configurations as .json files on the instance's disk. after a run
is complete, manual AWS CLI commanmds upload both of the files to a private
S3 bucket. Using the S3 bucket, allows the files to survive the termination
of the EC2 instance and allows downloads to a personal machine.

	An IAM role attached to the instance gives temporary credentials to
access the S3 bucket. It allows listing, uploadng, and retrieving objects
within the experiments/ prefix. This limits access to the operations and 
storage location required by the experiment workflow
