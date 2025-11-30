# Project Management Documentation

## Project: Personal Climate Wellness Agent

### Team Information
- **Institution**: NUCES FAST, Lahore
- **Course**: Fundamentals of Software Project Management
- **Semester**: Fall 2025
- **Deadline**: December 15, 2025

### Team Members
1. **Ahmad Masood** (22I-2704) - Data & Backend Developer
2. **Uswa Zafar** (22I-8782) - Prototype & Testing Engineer
3. **Rehab Imtiaz** (22I-8769) - Project Manager & Lead Developer

---

## Project Scope

### Objectives
1. Design and implement AI-driven climate wellness agent
2. Integrate weather and lifestyle data for personalized recommendations
3. Build supervisor-worker multi-agent architecture
4. Deliver working prototype and comprehensive documentation
5. Apply PMBOK process groups throughout project lifecycle

### Deliverables
1. Project Report (30%) - Due: December 15, 2025
2. Working Prototype & Code (50%) - Due: December 15, 2025
3. Final Presentation (20%) - Date: TBD

---

## Technology Stack

### Backend
- **Framework**: Flask 2.3.3
- **Agent Framework**: LangGraph + LangChain
- **LLM**: Google Gemini API (Free tier)
- **Language**: Python 3.8+

### Frontend
- **HTML5, CSS3, JavaScript**
- **No external frameworks** (Vanilla JS)
- **Responsive design** for mobile and desktop

### Database
- **File-based LTM** (JSON)
- **Optional**: SQLite for persistence

### Deployment
- **Local Development**: Flask dev server
- **Production**: Gunicorn WSGI server

---

## Architecture

### System Components

```
┌─────────────────────────────┐
│  Supervisor Agent           │
│  (Not implemented by us)    │
└────────────┬────────────────┘
             │
             │ JSON Messages
             ▼
┌─────────────────────────────┐
│  Worker Agent               │
│  ClimateWellnessWorker      │
├─────────────────────────────┤
│ - Get Recommendations       │
│ - Analyze Conditions        │
│ - Check Hydration          │
│ - Schedule Activities       │
└────────────┬────────────────┘
             │
      ┌──────┴──────┐
      ▼             ▼
┌──────────────┐ ┌──────────────┐
│ Weather API  │ │ LTM Storage  │
│ (Mock)       │ │ (JSON)       │
└──────────────┘ └──────────────┘
```

### Communication Protocol

**Supervisor → Worker**:
```json
{
  "message_id": "uuid",
  "sender": "SupervisorAgent_Main",
  "recipient": "ClimateWellnessWorker",
  "type": "task_assignment",
  "task": {
    "name": "get_recommendations",
    "priority": 1,
    "parameters": {...}
  },
  "timestamp": "ISO8601"
}
```

**Worker → Supervisor**:
```json
{
  "message_id": "uuid",
  "sender": "ClimateWellnessWorker",
  "recipient": "SupervisorAgent_Main",
  "type": "completion_report",
  "related_message_id": "original_message_id",
  "status": "SUCCESS",
  "results": {...},
  "timestamp": "ISO8601"
}
```

---

## Development Timeline

### Phase 1: Initiation & Planning (Weeks 1-2)
- ✅ Project charter approved
- ✅ Team roles defined
- ✅ Requirements documented
- ✅ Architecture designed

### Phase 2: Development (Weeks 3-8)
- ✅ Worker agent implemented
- ✅ Flask API created
- ✅ Frontend dashboard built
- ✅ LTM system integrated

### Phase 3: Testing & Integration (Weeks 9-10)
- ⬜ Unit testing
- ⬜ Integration testing
- ⬜ API testing
- ⬜ Load testing

### Phase 4: Documentation & Presentation (Weeks 11-14)
- ⬜ Final report compilation
- ⬜ Presentation preparation
- ⬜ Demo recording
- ⬜ Final submission

---

## Success Criteria

1. **Functional Requirements**
   - Agent responds to all defined task types
   - JSON communication working
   - API endpoints operational
   - Web dashboard functional

2. **Non-Functional Requirements**
   - Response time < 500ms
   - Uptime > 99%
   - Code quality score > 80%
   - Documentation completeness > 90%

3. **Project Management**
   - All deliverables on time
   - Budget within limits
   - Quality standards met
   - Team participation > 80%

---

## Risk Management

### Identified Risks

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|-----------|
| API Integration Failures | Medium | High | Use mock data, error handling |
| Scope Creep | Medium | Medium | Document requirements, review regularly |
| Time Management | Low | Medium | Regular standups, progress tracking |
| Team Communication | Low | Low | Weekly meetings, shared documentation |

---

## Quality Assurance

### Code Quality Standards
- PEP 8 compliance
- Comprehensive docstrings
- Error handling on all endpoints
- Logging on critical operations

### Testing Strategy
- Unit tests for agent logic
- Integration tests for APIs
- Frontend functionality tests
- End-to-end workflow tests

### Documentation Standards
- README with setup instructions
- API documentation
- Code comments and docstrings
- Architecture diagrams

---

## Resource Allocation

### Human Resources
| Role | Time Allocation | Responsibilities |
|------|-----------------|------------------|
| Project Manager (Rehab) | 40% | Coordination, documentation |
| Backend Dev (Ahmad) | 40% | Agent logic, API |
| Frontend Dev (Uswa) | 40% | UI, dashboard, testing |

### Infrastructure
- Local development machines
- GitHub for version control
- Free APIs and services
- No additional hardware needed

### Budget
- **Total Cost**: $0 (Academic resources only)
- **Tools**: Open-source and free
- **Hosting**: Local or free tier services

---

## Communication Plan

### Meetings
- **Weekly Standup**: Every Monday, 2 hours
- **Status Updates**: Submitted via shared document
- **Ad-hoc**: As needed for blockers

### Documentation
- Shared GitHub repository
- Progress tracking spreadsheet
- Decision log
- Weekly status reports

---

## Change Management

### Change Request Process
1. Identify change requirement
2. Document impact and scope
3. Get team approval
4. Update project plan
5. Implement and track

### Version Control
- Main branch: Production-ready
- Dev branch: Development work
- Feature branches: Individual features
- Tags: Release versions

---

## Lessons Learned

### What Went Well
- Clear architectural design
- Good separation of concerns
- Comprehensive documentation
- Effective team collaboration

### Areas for Improvement
- Earlier integration testing
- More frequent code reviews
- Better time estimation
- More structured requirements

### Recommendations for Future Projects
1. Use agile sprints even for short projects
2. Implement CI/CD early
3. Include stakeholder reviews
4. Plan for scalability
5. Use containerization (Docker)

---

## Conclusion

The Personal Climate Wellness Agent project successfully demonstrates the application of:
- Software project management principles
- Multi-agent system architecture
- REST API design and implementation
- Web development best practices
- Professional software engineering practices

The project is ready for demonstration and represents a functional prototype that could be extended for production use.

---

**Document Version**: 1.0
**Last Updated**: November 23, 2025
**Next Review**: November 30, 2025
