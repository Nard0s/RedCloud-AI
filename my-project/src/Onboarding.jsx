import React, { useState } from 'react';
import { db } from './firebase';
import { doc, setDoc } from "firebase/firestore";
import { signOut } from "firebase/auth";
import { auth } from './firebase';
import logo from './logo.png';

const Onboarding = ({ user, profile, onComplete, colorTheme }) => {
  const [service, setService] = useState('');
  const [customService, setCustomService] = useState('');
  const [isSaving, setIsSaving] = useState(false);

  // Services and Industries
  const services = [
    "Cloud Hosting", "AI Solutions", "Networking", "Cybersecurity", "ERP (CNET)", "E-Commerce (HuluBeje)", "Other"
  ];

  const handleFinish = async () => {
    if ((service === 'Other' && !customService.trim()) || !service) {
      return alert("Please select a service you’re interested in.");
    }

    setIsSaving(true);
    try {
      const finalService = service === "Other" ? customService : service;
      const profileData = {
        ...profile,
        serviceInterest: finalService,
        setupComplete: true,
        isEditing: false
      };

      await setDoc(doc(db, "users", user.uid), profileData, { merge: true });
      onComplete(profileData);
    } catch (err) {
      alert("Error: " + err.message);
    } finally {
      setIsSaving(false);
    }
  };

  return (
    <div className="h-full min-h-screen w-full flex flex-col md:flex-row overflow-hidden bg-white dark:bg-[#09090b] text-slate-900 dark:text-white transition-colors duration-500">

      {/* LEFT PANEL - Visual & Brand */}
      <div className="relative hidden md:flex w-5/12 lg:w-1/2 bg-black items-center justify-center overflow-hidden">

        {/* Abstract Dynamic Background */}
        <div className="absolute inset-0 bg-[#09090b]">
          <div className="absolute top-[-20%] left-[-20%] w-[80%] h-[80%] rounded-full bg-[var(--color-primary)] opacity-20 blur-[150px] animate-pulse-slow" />
          <div className="absolute bottom-[-10%] right-[-10%] w-[60%] h-[60%] rounded-full bg-[var(--color-primary)] opacity-10 blur-[120px]" />
          <div className="absolute inset-0 bg-[url('https://grainy-gradients.vercel.app/noise.svg')] opacity-20 brightness-100 contrast-150 mix-blend-overlay"></div>
        </div>

        {/* Content Overlay */}
        <div className="relative z-10 p-12 text-white/90 backdrop-blur-sm">
          <div className="w-46 h-26 mb-8 rounded-2xl bg-white/10 border border-white/10 flex items-center justify-center backdrop-blur-md shadow-2xl">
            <img src={logo} alt="RedCloud" className="w-30 h-10 drop-shadow-lg" />
          </div>
          <h1 className="text-5xl font-extrabold tracking-tight mb-6 leading-tight">
            Digital <br /> Solutions <br /> <span className="text-transparent bg-clip-text bg-gradient-to-r from-[var(--color-primary)] to-white">Simplified.</span>
          </h1>
          <p className="text-lg text-white/50 max-w-md font-light leading-relaxed">
            Your RedCloud AI assistant for cloud hosting, CNET ERP, HuluBeje, networking, and fintech integrations.
          </p>
        </div>
      </div>

      {/* RIGHT PANEL - Form */}
      <div className="flex-1 flex flex-col justify-center items-center p-6 md:p-12 lg:p-24 relative">

        {/* Back Button */}
        <button
          onClick={() => signOut(auth)}
          className="absolute top-6 left-6 md:top-8 md:left-8 flex items-center gap-2 text-sm font-medium text-slate-500 hover:text-slate-900 dark:hover:text-white transition-colors group"
        >
          <svg className="w-5 h-5 group-hover:-translate-x-1 transition-transform" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><line x1="19" y1="12" x2="5" y2="12"></line><polyline points="12 19 5 12 12 5"></polyline></svg>
          Back
        </button>

        <div className="w-full max-w-md space-y-10 animate-fade-in-up">

          <div className="space-y-2 text-center md:text-left">
            <h2 className="text-3xl font-bold tracking-tight">Set up your profile</h2>
            <p className="text-slate-500 dark:text-slate-400">
              Tell us what you’re interested in so we can personalize your experience.
            </p>
          </div>

          <div className="space-y-8">

            {/* Service Interest */}
            <div className="space-y-4">
              <label className="text-sm font-medium text-slate-900 dark:text-slate-200">Service Interest</label>
              <div className="relative">
                <CustomSelect
                  options={services}
                  value={service}
                  placeholder="Select Service"
                  onChange={setService}
                />
              </div>

              {service === "Other" && (
                <input
                  type="text"
                  placeholder="Type the service..."
                  className="w-full bg-transparent border-b border-slate-200 dark:border-white/10 py-2 px-1 text-slate-900 dark:text-white placeholder:text-slate-400 focus:outline-none focus:border-[var(--color-primary)] transition-colors animate-slide-down"
                  value={customService}
                  onChange={(e) => setCustomService(e.target.value)}
                />
              )}
            </div>

            {/* Action */}
            <button
              onClick={handleFinish}
              disabled={isSaving}
              className="w-full h-14 bg-[var(--color-primary)] text-white rounded-xl font-bold text-lg hover:opacity-90 active:scale-[0.98] transition-all shadow-xl shadow-[var(--color-primary)]/20 flex items-center justify-center gap-2 group"
            >
              {isSaving ? "Personalizing..." : "Get Started"}
              {!isSaving && <svg className="w-5 h-5 group-hover:translate-x-1 transition-transform" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17 8l4 4m0 0l-4 4m4-4H3" /></svg>}
            </button>

          </div>
        </div>

        {/* Footer Help */}
        <p className="absolute bottom-6 text-xs text-slate-400">
          Need help? <a href="#" className="underline hover:text-[var(--color-primary)]">Contact Support</a>
        </p>

      </div>
    </div>
  );
};

const CustomSelect = ({ options, value, onChange, placeholder }) => {
  const [isOpen, setIsOpen] = useState(false);

  return (
    <div className="relative">
      <button
        type="button"
        onClick={() => setIsOpen(!isOpen)}
        className="w-full flex items-center justify-between px-4 py-4 rounded-xl bg-slate-50 dark:bg-white/5 border border-slate-200 dark:border-white/10 text-slate-900 dark:text-white hover:bg-slate-100 dark:hover:bg-white/10 transition-all font-medium"
      >
        <span className="truncate">{value || placeholder}</span>
        <span className="text-slate-400 text-xs">▼</span>
      </button>

      {isOpen && (
        <div
          className="absolute z-50 top-full left-0 right-0 mt-2 bg-white dark:bg-[#1f1f23] border border-slate-200 dark:border-white/10 rounded-xl shadow-xl max-h-60 overflow-y-auto animate-fade-in-up"
          style={{ maxHeight: "240px", overflowY: "auto" }}
        >
          {options.map(opt => (
            <div
              key={opt}
              onClick={() => { onChange(opt); setIsOpen(false); }}
              className={`px-4 py-2.5 text-sm cursor-pointer transition-colors ${value === opt
                ? 'bg-[var(--color-primary)]/10 text-[var(--color-primary)] font-medium'
                : 'text-slate-700 dark:text-slate-300 hover:bg-slate-50 dark:hover:bg-white/5'
                }`}
            >
              {opt}
            </div>
          ))}
        </div>
      )}

      {isOpen && <div className="fixed inset-0 z-40" onClick={() => setIsOpen(false)} />}
    </div>
  );
};

export default Onboarding;