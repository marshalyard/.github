<img src="https://raw.githubusercontent.com/marshalyard/.github/main/assets/logo.svg" alt="marshalyard logo" width="120">

# marshalyard

A marshalling yard is where loose wagons get sorted into trains. This is where loose ideas get
sorted into a cloud. Hopefully with fewer derailments.

**What:** a small, modular serverless platform, from a Raspberry Pi to Kubernetes.

**Why:** to learn how clouds work by building one. Yes, big companies have already done it.
They did not let us watch.

<img src="https://raw.githubusercontent.com/marshalyard/.github/main/assets/yard.svg" alt="The components as a rail yard. Requests enter through gatehouse and events through pointsman, and both reach functions in roundhouse. goodshed holds their code. stationmaster, signalbox, yardmaster and yard manage it; siding, depot, lockers and ledger store things. gatehouse, goodshed, logbook, pointsman, roundhouse, signalbox and stationmaster are released." width="100%">

**Working today:** send an event, and a WebAssembly function runs. Events survive a crash and are
retried. You declare functions and what feeds them, and can read what they print. Policies decide which program may send
or call what, and tenants share the yard without seeing each other's events. One command puts it on a Linux machine, and a
[short page](https://marshalyard.github.io/docs/first-function.html) leads to the first function. People cannot sign in
yet, and nothing here has been used in production.

| Component | Job | State |
|---|---|---|
| [pointsman](https://github.com/marshalyard/pointsman) | routes events (CloudEvents) | released, early |
| [roundhouse](https://github.com/marshalyard/roundhouse) | runs functions: WebAssembly, and container images as a first step | released, early |
| [telegraph](https://github.com/marshalyard/telegraph) | the Rust library they share: signed identities, permissions, traces | released, early |
| [stationmaster](https://github.com/marshalyard/stationmaster) | decides who may do what, like AWS IAM; no sign-in for people yet | released, early |
| [goodshed](https://github.com/marshalyard/goodshed) | the registry for the code of functions, like AWS ECR | released, early |
| [trainset](https://github.com/marshalyard/trainset) | installs all of it on one machine with one command | released, early |
| [signalbox](https://github.com/marshalyard/signalbox) | the control plane and the `yard` command line, like AWS CloudFormation | released, early |
| [logbook](https://github.com/marshalyard/logbook) | searchable logs, like AWS CloudWatch | released, early |
| [gatehouse](https://github.com/marshalyard/gatehouse) | the API gateway, like AWS API Gateway; installed by trainset, which adds TLS in front; not yet reviewed for the internet | released, very early |
| [turntable](https://github.com/marshalyard/turntable) | starts functions in containers for roundhouse, and alone holds the container engine; trainset does not set it up yet | released, early |
| everything else | the rest of the cloud | very high quality vapour |

The [roadmap](https://marshalyard.github.io/docs/roadmap.html) says what comes next.

📖 [Documentation](https://marshalyard.github.io/docs/)

### Is AI used here?

Yes. The purpose is to learn, and AI is a tool here for writing code and documents. Every
decision is made by a human, who also gets the blame.
