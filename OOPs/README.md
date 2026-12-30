# Object-Oriented Programming

How to build programs out of objects that protect their own data, work together and can be extended without being rewritten. Every idea starts with a problem, shows the solution in a small Java program, and ends with the questions interviewers ask.

All examples are written in **Java** (17 or newer; the few features from later versions are marked). The section is about object-oriented thinking. Collections, exceptions, threads and the JVM have their own place in [Java Backend Mastery](https://github.com/BenGJ10/Java-Backend-Mastery).

**New to the subject?** Read the sections in order. **Short on time?** Start with the lessons marked ⭐, which come up most often in interviews.

![The four pillars of OOP](Introduction/diagrams/four-pillars.svg)

---

## Lessons

### 1. Introduction

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [What is OOP](Introduction/1.%20What%20is%20OOP.md) ⭐ | Explain why OOP was invented and what an object is |
| 2 | [Classes and Objects](Introduction/2.%20Classes%20and%20Objects.md) ⭐ | Draw objects and references in memory; explain pass by value |
| 3 | [Constructors](Introduction/3.%20Constructors.md) ⭐ | Overload and chain constructors; make shallow and deep copies |
| 4 | [Four Pillars of OOP](Introduction/4.%20Four%20Pillars%20of%20OOP.md) ⭐ | Show all four pillars in a single example |

### 2. Encapsulation and Abstraction

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [Encapsulation](Encapsulation%20and%20Abstraction/1.%20Encapsulation.md) ⭐ | Protect the rules of an object, and say why setters aren't enough |
| 2 | [Access Modifiers](Encapsulation%20and%20Abstraction/2.%20Access%20Modifiers.md) ⭐ | Choose between the four levels and explain `protected` |
| 3 | [Immutable Objects](Encapsulation%20and%20Abstraction/3.%20Immutable%20Objects.md) | Write a truly immutable class, with defensive copies |
| 4 | [Abstraction](Encapsulation%20and%20Abstraction/4.%20Abstraction.md) ⭐ | Separate what from how; tell it apart from encapsulation |
| 5 | [Abstract Classes](Encapsulation%20and%20Abstraction/5.%20Abstract%20Classes.md) ⭐ | Use abstract classes and the Template Method pattern |
| 6 | [Interfaces](Encapsulation%20and%20Abstraction/6.%20Interfaces.md) ⭐ | Program to an interface; use default, static and private methods |
| 7 | [Abstract Class vs Interface](Encapsulation%20and%20Abstraction/7.%20Abstract%20Class%20vs%20Interface.md) ⭐ | Decide between the two and give reasons |

### 3. Keywords

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [static](Keywords/1.%20static%20Keyword.md) ⭐ | Explain what belongs to the class and what to the object |
| 2 | [this](Keywords/2.%20this%20Keyword.md) | Use `this` for fields, constructors and method chaining |
| 3 | [super](Keywords/3.%20super%20Keyword.md) | Reach the parent part of an object |
| 4 | [final](Keywords/4.%20final%20Keyword.md) ⭐ | Use `final` on variables, methods and classes |
| 5 | [abstract](Keywords/5.%20abstract%20Keyword.md) | Know the rules and forbidden combinations |

### 4. Inheritance

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [Overview of Inheritance](Inheritance/1.%20Overview%20of%20Inheritance.md) ⭐ | Say what is inherited and when "is a" is true |
| 2 | [Superclasses and Subclasses](Inheritance/2.%20super%20and%20sub%20Classes.md) | Look inside a child object and design a hierarchy |
| 3 | [Types of Inheritance](Inheritance/3.%20Types%20of%20Inheritance.md) ⭐ | Name the five types and what Java allows |
| 4 | [Access Specifiers in Inheritance](Inheritance/4.%20Access%20Specifiers%20in%20Inheritance.md) | Say what a child can see and why fields stay private |
| 5 | [Constructors in Inheritance](Inheritance/5.%20Constructors%20in%20Inheritance.md) ⭐ | Predict the complete initialization order |
| 6 | [Diamond Problem](Inheritance/6.%20Diamond%20Problem.md) ⭐ | Explain the problem and Java's three rules |
| 7 | [Upcasting and Downcasting](Inheritance/7.%20Upcasting%20and%20Downcasting.md) ⭐ | Cast safely with `instanceof` patterns |
| 8 | [Sealed Classes](Inheritance/8.%20Sealed%20Classes.md) | Limit the subclasses and write complete switches |

### 5. Polymorphism

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [Overview of Polymorphism](Polymorphism/1.%20Overview%20of%20Polymorphism.md) ⭐ | Tell compile-time and runtime polymorphism apart |
| 2 | [Method Overloading](Polymorphism/2.%20Method%20Overloading.md) ⭐ | Predict which overload the compiler chooses |
| 3 | [Method Overriding](Polymorphism/3.%20Method%20Overriding.md) ⭐ | Predict which version runs, and know all the rules |
| 4 | [Dynamic Method Dispatch](Polymorphism/4.%20Dynamic%20Method%20Dispatch.md) | Explain method tables, binding and double dispatch |

### 6. Object Relationships

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [Association, Aggregation and Composition](Object%20Relationships/1.%20Association%20Aggregation%20and%20Composition.md) ⭐ | Choose the right relationship by lifetime and ownership |
| 2 | [Reading Class Diagrams](Object%20Relationships/2.%20Reading%20Class%20Diagrams.md) | Read and draw UML class diagrams |
| 3 | [Coupling and Cohesion](Object%20Relationships/3.%20Coupling%20and%20Cohesion.md) | Judge a design by its two most important measures |

### 7. Design

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [SOLID Principles](Design/1.%20SOLID%20Principles.md) ⭐ | Explain each principle with a before and an after |
| 2 | [equals and hashCode](Design/2.%20equals%20and%20hashCode.md) ⭐ | Write both correctly and explain the contract |
| 3 | [Composition over Inheritance](Design/3.%20Composition%20over%20Inheritance.md) ⭐ | Explain the fragile base class and the alternative |
| 4 | [Basic Design Patterns](Design/4.%20Basic%20Design%20Patterns.md) ⭐ | Explain Singleton, Factory, Builder, Decorator, Strategy and Observer |
| 5 | [Case Study: Parking Lot](Design/5.%20Case%20Study%20Parking%20Lot.md) ⭐ | Solve a low-level design question step by step |

---

## Checklist

- [ ] I can explain the four pillars with one example instead of four definitions
- [ ] I can draw what `Car b = a;` does in memory
- [ ] I can say why a class with getters and setters for everything isn't encapsulated
- [ ] I can choose between an abstract class and an interface and give reasons
- [ ] I can predict the output when a parent and a child have static blocks, fields and constructors
- [ ] I can predict the output when overloading and overriding are combined
- [ ] I can explain the diamond problem and how Java resolves a conflict of default methods
- [ ] I can tell association, aggregation and composition apart
- [ ] I can write `equals()` and `hashCode()` and explain what breaks if one is missing
- [ ] I can explain each SOLID principle with a before and an after
- [ ] I can design a parking lot in 45 minutes and defend my decisions

---

## Diagrams

Every diagram is original. Each `.svg` has an editable `.drawio` file with the same name in the section's `diagrams/` folder. They are generated by the `oop_*.py` files in [`tools/diagrams`](../tools/diagrams).

## Further reading

- **Effective Java**, Joshua Bloch
- **Head First Design Patterns**, Freeman and Robson
- **Design Patterns**, Gamma, Helm, Johnson and Vlissides
- [Oracle: The Java Tutorials, Object-Oriented Programming Concepts](https://docs.oracle.com/javase/tutorial/java/concepts/)

---

[Back to the main guide](../README.md)
