# Plog - Project Overview

```
 ____  _
|  _ \| | ___   __ _
| |_) | |/ _ \ / _` |
|  __/| | (_) | (_| |
|_|   |_|\___/ \__, |
                |___/

A minimalist, private social media platform
for sharing photos with mutual friends.
```

## Vision

Plog is designed to be the opposite of mainstream social media. It's a calm, private space where you can share moments with your closest friends without the noise, algorithms, or attention-seeking mechanics of traditional platforms.

### What Makes Plog Different

| Traditional Social Media | Plog |
|---------------------------|------|
| 📊 Algorithmic feed | 📅 Chronological feed |
| 💰 Ads everywhere | ✨ No ads, ever |
| 👍 Likes and reactions | 🚫 No likes |
| 💬 Comments and arguments | 🤐 No comments |
| 📱 Infinite scrolling | 🔘 "Load more" button |
| 🌐 Public by default | 🔒 Private by default |
| 📈 Engagement metrics | 📷 Just photos |
| 🤖 AI recommendations | 👥 Mutual friends only |

## Core Principles

### 1. Privacy First
- All accounts are private by default
- Only mutual friends can see your posts
- No data selling, no tracking, no ads
- You control who sees your content

### 2. Simplicity
- One feature: sharing photos with captions
- No stories, reels, or other distractions
- Clean, minimal interface
- Focus on the photos, not the platform

### 3. Intentionality
- No infinite scroll - you choose to load more
- No notifications bombarding you
- No FOMO-inducing features
- Post when you want, view when you want

### 4. Authenticity
- No likes means no validation-seeking
- No comments means no performance anxiety
- Just share moments with friends
- Be yourself, not your brand

## Target Audience

### Who Is Plog For?

✅ **People who want to share photos with close friends**
- Without the pressure of public social media
- Without algorithmic manipulation
- Without corporate surveillance

✅ **Social media skeptics**
- Tired of engagement addiction
- Want a healthier relationship with technology
- Value privacy and simplicity

✅ **Photo enthusiasts**
- Want a simple way to share photos
- Don't need professional portfolio features
- Just want friends to see their moments

### Who Is Plog NOT For?

❌ Influencers seeking engagement
❌ Brands needing marketing platforms
❌ Users wanting public reach
❌ People addicted to likes/comments
❌ Those needing real-time communication (use messaging apps)

## Use Cases

### Example Scenarios

**👨‍👩‍👧‍👦 Family Updates**
Share family photos with close relatives without broadcasting to the world.

**🎒 Travel Memories**
Document your travels for friends without Instagram's pressure to perform.

**🎨 Creative Projects**
Share your art, cooking, or hobbies with friends who actually care.

**🐕 Pet Photos**
Because your dog is cute and your friends should see, but you don't need likes.

**🎉 Life Events**
Share important moments with your inner circle, not your entire network.

## Feature Comparison

### Step 1 (Current) ✅
- [x] Magic link authentication
- [x] User accounts
- [x] Private by default
- [x] Norwegian UI
- [x] Clean, minimal design

### Step 2 (Next)
- [ ] Photo upload
- [ ] Chronological feed
- [ ] Captions
- [ ] Edit captions
- [ ] "Load more" pagination

### Step 3
- [ ] Friend requests
- [ ] Mutual friendship requirement
- [ ] Pending requests view
- [ ] Accept/reject friends

### Step 4
- [ ] User search
- [ ] User profiles
- [ ] View friend's posts
- [ ] Edit profile

### Step 5
- [ ] Mobile optimization
- [ ] Performance tuning
- [ ] Security hardening
- [ ] Deployment ready

## Technology Philosophy

### Backend
**FastAPI + PostgreSQL + Tortoise ORM**
- Modern, fast, reliable
- Type-safe and well-documented
- Async for performance
- Simple to understand and maintain

### Frontend
**Next.js + TypeScript + Tailwind**
- Best-in-class React framework
- Type safety prevents bugs
- Fast and responsive
- Clean, minimal UI

### Architecture
**Simple, not simplistic**
- Easy to understand
- Easy to maintain
- Easy to deploy
- Room to grow

## Design Language

### Visual Style
- **Colors**: White background, black text, minimal accents
- **Typography**: Clean sans-serif, generous spacing
- **Layout**: Centered, card-based, maximum 600px width
- **Images**: Full-width in feed, thumbnails in grid
- **UI Elements**: Simple buttons, minimal borders

### Interaction Patterns
- **Navigation**: Header with logo and links
- **Actions**: Clear buttons, no hidden features
- **Feedback**: Simple messages, no popups
- **Loading**: Obvious loading states
- **Errors**: Clear error messages

### Voice & Tone (Norwegian)
- **Friendly**: "du" form, conversational
- **Clear**: Direct language, no jargon
- **Calm**: No urgency, no pressure
- **Helpful**: Explain what's happening

## Development Principles

### Code Quality
1. **Readability over cleverness**
   - Clear variable names
   - Comments where needed
   - Simple logic

2. **Type safety**
   - TypeScript in frontend
   - Pydantic models in backend
   - Catch errors early

3. **Testing**
   - Unit tests for logic
   - Integration tests for flows
   - Manual testing for UX

4. **Documentation**
   - Clear README files
   - Inline comments
   - API documentation

### Process
1. **Plan before coding**
   - Understand the feature
   - Design the approach
   - Write it down

2. **Build incrementally**
   - Small, focused changes
   - Test as you go
   - Deploy frequently

3. **Review thoroughly**
   - Self-review first
   - Peer review second
   - User testing third

4. **Maintain quality**
   - Fix bugs quickly
   - Refactor when needed
   - Keep dependencies updated

## Success Metrics

### What Success Looks Like

**User Perspective:**
- ✅ Easy to use
- ✅ Feels calm and unrushed
- ✅ Actually use it regularly
- ✅ Share with friends naturally
- ✅ Don't feel anxious

**Technical Perspective:**
- ✅ Fast page loads (< 2s)
- ✅ No bugs or crashes
- ✅ Works on all devices
- ✅ Reliable email delivery
- ✅ Secure and private

**Business Perspective:**
- ✅ Sustainable to run
- ✅ Easy to maintain
- ✅ Growing organically
- ✅ No need for ads/tracking
- ✅ Happy users

### What We DON'T Measure

❌ Engagement metrics
❌ Time on site
❌ Posts per user
❌ Daily active users
❌ Growth hacking metrics

These traditional metrics incentivize addictive design. Plog optimizes for user wellbeing, not engagement.

## Roadmap

### Current Status
**Phase**: Step 1 Complete ✅
**Features**: Authentication, basic structure
**Status**: Development-ready, not production-ready

### Short Term (1-2 months)
- Complete Step 2: Posts & Feed
- Complete Step 3: Friend System
- Complete Step 4: Search & Profile
- Complete Step 5: Polish & Deploy

### Medium Term (3-6 months)
- Launch to friends & family
- Gather feedback
- Iterate based on usage
- Improve performance

### Long Term (6+ months)
- Consider additional features:
  - Albums/collections
  - Photo metadata (location, date)
  - Export your data
  - Multiple photos per post
  - Profile pictures
- Evaluate sustainability
- Consider open source community

## Contributing

### Ways to Contribute

🔨 **Code**
- Fix bugs
- Add features
- Improve performance
- Write tests

📚 **Documentation**
- Improve guides
- Add examples
- Write tutorials
- Translate docs

🎨 **Design**
- UI improvements
- UX feedback
- Visual design
- Accessibility

🐛 **Testing**
- Find bugs
- Test features
- Provide feedback
- Report issues

### Getting Started

1. Read [docs/GETTING_STARTED.md](GETTING_STARTED.md)
2. Set up development environment
3. Pick a task from [STATUS.md](../STATUS.md)
4. Follow [CONTRIBUTING.md](../CONTRIBUTING.md)
5. Submit a Pull Request

## Philosophy

> "The best interface is no interface. The best algorithm is chronological. The best engagement metric is whether people feel better after using your product."

Plog is built on the belief that social media doesn't have to be toxic. It can be:
- A tool, not an addiction
- Simple, not overwhelming
- Private, not performative
- Calm, not anxiety-inducing

We're building the social platform we wish existed.

## Questions?

- **Technical**: See [ARCHITECTURE.md](../ARCHITECTURE.md)
- **Setup**: See [SETUP.md](../SETUP.md) or [GETTING_STARTED.md](GETTING_STARTED.md)
- **Contributing**: See [CONTRIBUTING.md](../CONTRIBUTING.md)
- **Status**: See [STATUS.md](../STATUS.md)
- **Quick Help**: See [QUICKREF.md](../QUICKREF.md)

---

**Built with care for a calmer internet** 📷 ✨

Project started: 2025
Current version: 0.1.0 (Step 1 Complete)
License: MIT
Language: English (code), Norwegian (UI)
