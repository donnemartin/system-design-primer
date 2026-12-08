*[English](index.md) ∙ [日本語](https://github.com/IL1RO3/system-design-primer-readthedocs/blob/master/README-ja.md) ∙ [简体中文](https://github.com/IL1RO3/system-design-primer-readthedocs/blob/master/README-zh-Hans.md) ∙ [繁體中文](https://github.com/IL1RO3/system-design-primer-readthedocs/blob/master/README-zh-TW.md) | [العَرَبِيَّة‎](https://github.com/donnemartin/system-design-primer/issues/170) ∙ [বাংলা](https://github.com/donnemartin/system-design-primer/issues/220) ∙ [Português do Brasil](https://github.com/donnemartin/system-design-primer/issues/40) ∙ [Deutsch](https://github.com/donnemartin/system-design-primer/issues/186) ∙ [ελληνικά](https://github.com/donnemartin/system-design-primer/issues/130) ∙ [עברית](https://github.com/donnemartin/system-design-primer/issues/272) ∙ [Italiano](https://github.com/donnemartin/system-design-primer/issues/104) ∙ [한국어](https://github.com/donnemartin/system-design-primer/issues/102) ∙ [فارسی](https://github.com/donnemartin/system-design-primer/issues/110) ∙ [Polski](https://github.com/donnemartin/system-design-primer/issues/68) ∙ [русский язык](https://github.com/donnemartin/system-design-primer/issues/87) ∙ [Español](https://github.com/donnemartin/system-design-primer/issues/136) ∙ [ภาษาไทย](https://github.com/donnemartin/system-design-primer/issues/187) ∙ [Türkçe](https://github.com/donnemartin/system-design-primer/issues/39) ∙ [tiếng Việt](https://github.com/donnemartin/system-design-primer/issues/127) ∙ [Français](https://github.com/donnemartin/system-design-primer/issues/250) | [Add Translation](https://github.com/donnemartin/system-design-primer/issues/28)*

**Help [translate](translations.md) this guide!**

# The System Design Primer

![Diagram](images/jj3A5N8.png)

## Motivation

> Learn how to design large-scale systems.
>
> Prep for the system design interview.

### Learn how to design large-scale systems

Learning how to design scalable systems will help you become a better engineer.

System design is a broad topic.  There are a **vast number of resources scattered throughout the web** on system design principles.

This repo is an **organized collection** of resources to help you learn how to build systems at scale.

### Learn from the open source community

This is a continually updated, open source project.

[Contributions](#contributing) are welcome!

### Prep for the system design interview

In addition to coding interviews, system design is a **required component** of the **technical interview process** at many tech companies.

**Practice common system design interview questions** and **compare** your results with **sample solutions**: discussions, code, and diagrams.

Additional topics for interview prep:

* [Study guide](interview-prep/study-guide.md)
* [How to approach a system design interview question](interview-prep/how-to-approach.md)
* [System design interview questions, **with solutions**](system-design-solutions/index.md)
* [Object-oriented design interview questions, **with solutions**](object-oriented-design/index.md)
* [Additional system design interview questions](appendix/additional-questions.md)

## Anki flashcards

![Diagram](images/zdCAkB3.png)

The provided [Anki flashcard decks](https://apps.ankiweb.net/) use spaced repetition to help you retain key system design concepts.

* [System design deck](https://github.com/donnemartin/system-design-primer/tree/master/resources/flash_cards/System%20Design.apkg)
* [System design exercises deck](https://github.com/donnemartin/system-design-primer/tree/master/resources/flash_cards/System%20Design%20Exercises.apkg)
* [Object oriented design exercises deck](https://github.com/donnemartin/system-design-primer/tree/master/resources/flash_cards/OO%20Design.apkg)

Great for use while on-the-go.

### Coding Resource: Interactive Coding Challenges

Looking for resources to help you prep for the [**Coding Interview**](https://github.com/donnemartin/interactive-coding-challenges)?

![Diagram](images/b4YtAEN.png)

Check out the sister repo [**Interactive Coding Challenges**](https://github.com/donnemartin/interactive-coding-challenges), which contains an additional Anki deck:

* [Coding deck](https://github.com/donnemartin/interactive-coding-challenges/tree/master/anki_cards/Coding.apkg)

## Contributing

> Learn from the community.

Feel free to submit pull requests to help:

* Fix errors
* Improve sections
* Add new sections
* [Translate](https://github.com/donnemartin/system-design-primer/issues/28)

Content that needs some polishing is placed [under development](appendix/under-development.md).

Review the [Contributing Guidelines](contributing.md).

## Index of system design topics

> Summaries of various system design topics, including pros and cons.  **Everything is a trade-off**.
>
> Each section contains links to more in-depth resources.

![Diagram](images/jrUBAF7.png)

* [System design topics: start here](topics/start-here.md)
    * [Step 1: Review the scalability video lecture](topics/start-here.md#step-1-review-the-scalability-video-lecture)
    * [Step 2: Review the scalability article](topics/start-here.md#step-2-review-the-scalability-article)
    * [Next steps](topics/start-here.md#next-steps)
* [Performance vs scalability](topics/performance-vs-scalability.md)
* [Latency vs throughput](topics/latency-vs-throughput.md)
* [Availability vs consistency](topics/availability-vs-consistency.md)
    * [CAP theorem](topics/availability-vs-consistency.md#cap-theorem)
        * [CP - consistency and partition tolerance](topics/availability-vs-consistency.md#cp-consistency-and-partition-tolerance)
        * [AP - availability and partition tolerance](topics/availability-vs-consistency.md#ap-availability-and-partition-tolerance)
* [Consistency patterns](topics/consistency-patterns.md)
    * [Weak consistency](topics/consistency-patterns.md#weak-consistency)
    * [Eventual consistency](topics/consistency-patterns.md#eventual-consistency)
    * [Strong consistency](topics/consistency-patterns.md#strong-consistency)
* [Availability patterns](topics/availability-patterns.md)
    * [Fail-over](topics/availability-patterns.md#fail-over)
    * [Replication](topics/availability-patterns.md#replication)
    * [Availability in numbers](topics/availability-patterns.md#availability-in-numbers)
* [Domain name system](topics/dns.md)
* [Content delivery network](topics/cdn.md)
    * [Push CDNs](topics/cdn.md#push-cdns)
    * [Pull CDNs](topics/cdn.md#pull-cdns)
* [Load balancer](topics/load-balancer.md)
    * [Active-passive](topics/availability-patterns.md#active-passive)
    * [Active-active](topics/availability-patterns.md#active-active)
    * [Layer 4 load balancing](topics/load-balancer.md#layer-4-load-balancing)
    * [Layer 7 load balancing](topics/load-balancer.md#layer-7-load-balancing)
    * [Horizontal scaling](topics/load-balancer.md#horizontal-scaling)
* [Reverse proxy (web server)](topics/reverse-proxy.md)
    * [Load balancer vs reverse proxy](topics/reverse-proxy.md#load-balancer-vs-reverse-proxy)
* [Application layer](topics/application-layer.md)
    * [Microservices](topics/application-layer.md#microservices)
    * [Service discovery](topics/application-layer.md#service-discovery)
* [Database](topics/databases.md)
    * [Relational database management system (RDBMS)](topics/databases.md#relational-database-management-system-rdbms)
        * [Master-slave replication](topics/databases.md#master-slave-replication)
        * [Master-master replication](topics/databases.md#master-master-replication)
        * [Federation](topics/databases.md#federation)
        * [Sharding](topics/databases.md#sharding)
        * [Denormalization](topics/databases.md#denormalization)
        * [SQL tuning](topics/databases.md#sql-tuning)
    * [NoSQL](topics/databases.md#nosql)
        * [Key-value store](topics/databases.md#key-value-store)
        * [Document store](topics/databases.md#document-store)
        * [Wide column store](topics/databases.md#wide-column-store)
        * [Graph Database](topics/databases.md#graph-database)
    * [SQL or NoSQL](topics/databases.md#sql-or-nosql)
* [Cache](topics/caching.md)
    * [Client caching](topics/caching.md#client-caching)
    * [CDN caching](topics/caching.md#cdn-caching)
    * [Web server caching](topics/caching.md#web-server-caching)
    * [Database caching](topics/caching.md#database-caching)
    * [Application caching](topics/caching.md#application-caching)
    * [Caching at the database query level](topics/caching.md#caching-at-the-database-query-level)
    * [Caching at the object level](topics/caching.md#caching-at-the-object-level)
    * [When to update the cache](topics/caching.md#when-to-update-the-cache)
        * [Cache-aside](topics/caching.md#cache-aside)
        * [Write-through](topics/caching.md#write-through)
        * [Write-behind (write-back)](topics/caching.md#write-behind-write-back)
        * [Refresh-ahead](topics/caching.md#refresh-ahead)
* [Asynchronism](topics/asynchronism.md)
    * [Message queues](topics/asynchronism.md#message-queues)
    * [Task queues](topics/asynchronism.md#task-queues)
    * [Back pressure](topics/asynchronism.md#back-pressure)
* [Communication](topics/communication.md)
    * [Transmission control protocol (TCP)](topics/communication.md#transmission-control-protocol-tcp)
    * [User datagram protocol (UDP)](topics/communication.md#user-datagram-protocol-udp)
    * [Remote procedure call (RPC)](topics/communication.md#remote-procedure-call-rpc)
    * [Representational state transfer (REST)](topics/communication.md#representational-state-transfer-rest)
* [Security](topics/security.md)
* [Appendix](appendix/index.md)
    * [Powers of two table](appendix/index.md#powers-of-two-table)
    * [Latency numbers every programmer should know](appendix/index.md#latency-numbers-every-programmer-should-know)
    * [Additional system design interview questions](appendix/additional-questions.md)
    * [Real world architectures](appendix/real-world-architectures.md)
    * [Company architectures](appendix/company-architectures.md)
    * [Company engineering blogs](appendix/company-engineering-blogs.md)
* [Under development](appendix/under-development.md)
* [Credits](appendix/credits.md)
* [Contact info](appendix/contact-info.md)
* [License](appendix/license.md)
