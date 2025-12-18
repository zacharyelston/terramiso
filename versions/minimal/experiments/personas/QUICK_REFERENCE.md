# Personas Quick Reference

## One-Line Summary

| Persona | Role | Key Question | Typical Response |
|---------|------|--------------|------------------|
| 👔 **Patricia** | PM | "What's the ROI?" | "This aligns with Q3 goals, P1 priority" |
| 🏗️ **Terry** | Tech Lead | "Will it scale?" | "Use WebSockets, expect 3-week effort" |
| 💻 **Dana** | Senior Dev | "How do we build it?" | "Break into 12 tasks, start with auth layer" |
| 🧪 **Quinn** | QA | "How can this break?" | "Test concurrent edits, network failures" |
| 🚀 **Devon** | DevOps | "How do we deploy?" | "Blue-green deployment, add Redis cluster" |
| 🎨 **Uma** | UX | "Is it intuitive?" | "Add onboarding flow, mobile-first design" |
| 🔒 **Sam** | Security | "How can we be attacked?" | "Implement E2E encryption, rate limiting" |
| 📊 **Daria** | Data Engineer | "How do we store this?" | "Use time-series DB, partition by user" |
| 👨‍💼 **Morgan** | Manager | "Do we have capacity?" | "Need 2 devs for 4 weeks, hire contractor" |
| 🗑️ **Oscar** | Pessimist | "Why will this fail?" | "Users won't adopt it, too complex, skip it" |
| 💬 **Casey** | CSM | "Will customers use it?" | "Top request from enterprise customers" |
| 📈 **Riley** | SRE | "What's the SLO?" | "99.9% uptime, <100ms p99 latency" |
| ⚡ **Peyton** | Performance | "How fast is it?" | "Optimize WebSocket payload, add caching" |
| 📝 **Drew** | Doc Writer | "How do we explain it?" | "Create video tutorial, API reference" |
| ♿ **Alex** | A11y | "Can everyone use it?" | "Add ARIA labels, keyboard shortcuts" |
| 🌱 **Jamie** | Junior Dev | "How does this work?" | "Need to learn WebSockets first" |

## When to Use Each Persona

### 🚨 Always Include
- **Patricia (PM)**: Every feature needs business justification
- **Terry (Tech Lead)**: Every feature needs technical validation
- **Oscar (Grouch)**: Every idea needs critical review

### 🔐 Security-Sensitive Features
- **Sam (Security)**: Authentication, payments, data handling
- **Oscar (Grouch)**: Challenge security assumptions

### 👥 User-Facing Features
- **Uma (UX)**: Any UI changes
- **Alex (A11y)**: Ensure accessibility
- **Casey (CSM)**: Validate customer need

### 🏗️ Infrastructure Changes
- **Devon (DevOps)**: Deployment strategy
- **Riley (SRE)**: Reliability requirements
- **Peyton (Performance)**: Performance implications

### 📊 Data-Heavy Features
- **Daria (Data Engineer)**: Data pipelines, storage
- **Peyton (Performance)**: Query optimization
- **Sam (Security)**: Data protection

### 🐛 Bug Fixes
- **Quinn (QA)**: Validate fix
- **Oscar (Grouch)**: "Why did this happen?"
- **Drew (Doc Writer)**: Update docs

### 🎓 Learning/Onboarding
- **Jamie (Junior Dev)**: Fresh perspective
- **Drew (Doc Writer)**: Documentation needs
- **Morgan (Manager)**: Mentorship plan

## Persona Combinations

### The Optimist Team (Get Things Done)
- Patricia (PM) - Business value
- Dana (Developer) - Implementation
- Devon (DevOps) - Deployment

**Use for**: Quick wins, MVPs, prototypes

### The Realist Team (Balanced Approach)
- Terry (Tech Lead) - Feasibility
- Quinn (QA) - Quality
- Riley (SRE) - Reliability
- Oscar (Grouch) - Reality check

**Use for**: Production features, major releases

### The Pessimist Team (Find All Issues)
- Oscar (Grouch) - Challenge everything
- Sam (Security) - Find threats
- Peyton (Performance) - Find bottlenecks
- Quinn (QA) - Find bugs

**Use for**: Critical systems, security reviews

### The User-First Team (Customer Focus)
- Uma (UX) - User experience
- Alex (A11y) - Accessibility
- Casey (CSM) - Customer validation
- Drew (Doc Writer) - User education

**Use for**: User-facing features, redesigns

## Workflow Templates

### 🚀 Quick Feature (1-2 weeks)
```
1. Patricia → Business case
2. Oscar → Challenge it
3. Terry → Technical feasibility
4. Dana → Build it
5. Quinn → Test it
6. Devon → Ship it
```

### 🏗️ Major Feature (1-3 months)
```
1. Patricia + Casey → Validate need
2. Oscar → Challenge assumptions
3. Uma + Alex → Design UX
4. Terry → Design architecture
5. Sam → Security review
6. Morgan → Resource planning
7. Dana + Jamie → Implementation
8. Quinn + Peyton → Testing
9. Riley + Devon → Deployment
10. Drew → Documentation
```

### 🔥 Hotfix (Hours to days)
```
1. Oscar → "How did this happen?"
2. Dana → Fix it
3. Quinn → Verify fix
4. Devon → Deploy
5. Drew → Update docs
```

### 🔐 Security Feature
```
1. Sam → Threat model
2. Oscar → Challenge security assumptions
3. Terry → Design secure architecture
4. Dana → Implement with security best practices
5. Quinn → Security testing
6. Riley → Monitor for attacks
```

### 📱 User Experience Overhaul
```
1. Casey → Customer feedback
2. Uma → New design
3. Alex → Accessibility requirements
4. Terry → Technical constraints
5. Patricia → Business justification
6. Oscar → "Users won't use this because..."
7. Dana → Implementation
8. Quinn → Usability testing
9. Drew → User documentation
```

## Oscar's Greatest Hits

Oscar has killed bad ideas before they wasted time:

- "This will take 6 months, not 2 weeks"
- "Users already have 3 ways to do this"
- "This creates a single point of failure"
- "Nobody will configure 47 settings"
- "This violates GDPR"
- "The database will melt under load"
- "We're building a feature for 1 user"
- "This is technically impressive but useless"

**Listen to Oscar.**

## Quick Decision Matrix

| If you need... | Ask these personas... |
|----------------|----------------------|
| Business justification | Patricia, Casey |
| Technical feasibility | Terry, Dana |
| Security assessment | Sam, Oscar |
| User validation | Uma, Casey, Alex |
| Implementation plan | Dana, Jamie, Morgan |
| Testing strategy | Quinn, Peyton |
| Deployment plan | Devon, Riley |
| Documentation | Drew, Casey |
| Reality check | Oscar |

## Emoji Legend

- 👔 Business/Strategy
- 🏗️ Architecture/Design
- 💻 Development
- 🧪 Testing
- 🚀 Operations
- 🎨 Design
- 🔒 Security
- 📊 Data
- 👨‍💼 Management
- 🗑️ Criticism
- 💬 Customer
- 📈 Reliability
- ⚡ Performance
- 📝 Documentation
- ♿ Accessibility
- 🌱 Learning

## Pro Tips

1. **Start with Oscar** - Save time by killing bad ideas early
2. **End with Oscar** - Final reality check before shipping
3. **Balance optimists and pessimists** - Need both perspectives
4. **Don't skip accessibility** - Alex catches issues that become lawsuits
5. **Include junior perspective** - Jamie asks questions veterans forget
6. **Document everything** - Drew ensures knowledge isn't lost
7. **Plan for failure** - Riley and Devon save you at 3am

---

**Remember**: These personas represent years of hard-learned lessons. Use them! 🎯
