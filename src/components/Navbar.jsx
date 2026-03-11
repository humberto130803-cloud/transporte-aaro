import { useState, useEffect } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { FaBars, FaTimes, FaPhone } from 'react-icons/fa'
import { siteConfig } from '../siteConfig'

const navLinks = [
  { label: 'Inicio', href: '#inicio' },
  { label: 'Servicios', href: '#servicios' },
  { label: 'Nosotros', href: '#nosotros' },
  { label: 'Reseñas', href: '#resenas' },
  { label: 'Preguntas', href: '#faq' },
  { label: 'Contacto', href: '#contacto' },
]

export default function Navbar() {
  const [scrolled, setScrolled] = useState(false)
  const [open, setOpen] = useState(false)

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 40)
    window.addEventListener('scroll', onScroll)
    return () => window.removeEventListener('scroll', onScroll)
  }, [])

  return (
    <header
      className={`fixed top-0 left-0 right-0 z-50 transition-all duration-300 ${
        scrolled ? 'bg-[#2C1A0E]/95 backdrop-blur-md shadow-lg py-2' : 'bg-transparent py-4'
      }`}
    >
      <div className="max-w-7xl mx-auto px-4 sm:px-6 flex items-center justify-between">
        {/* Logo */}
        <a href="#inicio" className="flex items-center gap-3 group">
          <div className="w-10 h-10 rounded-xl bg-[#7B4F2E] flex items-center justify-center shadow-md">
            <span className="font-['Libre_Baskerville'] font-bold text-[#D4B896] text-lg leading-none">A</span>
          </div>
          <div className="flex flex-col leading-tight">
            <span className="font-['Libre_Baskerville'] font-bold text-white text-lg leading-none tracking-wide">
              Transporte AARO
            </span>
            <span className="text-[#D4B896] text-[10px] tracking-widest uppercase font-['Source_Sans_3']">
              Mudanzas · Acarreos · Bodegas
            </span>
          </div>
        </a>

        {/* Desktop Nav */}
        <nav className="hidden lg:flex items-center gap-6">
          {navLinks.map((link) => (
            <a
              key={link.href}
              href={link.href}
              className="text-white/80 hover:text-[#D4B896] text-sm font-['Source_Sans_3'] font-semibold tracking-wide transition-colors duration-200"
            >
              {link.label}
            </a>
          ))}
          <a
            href={`tel:${siteConfig.phoneClean}`}
            className="flex items-center gap-2 bg-[#7B4F2E] hover:bg-[#6B3E1E] text-white px-4 py-2 rounded-full text-sm font-['Source_Sans_3'] font-semibold transition-colors duration-200 shadow-md"
          >
            <FaPhone className="text-[#D4B896]" />
            {siteConfig.phone}
          </a>
        </nav>

        {/* Mobile toggle */}
        <button
          className="lg:hidden text-white p-2 rounded-lg hover:bg-white/10 transition-colors"
          onClick={() => setOpen(!open)}
          aria-label="Menú"
        >
          {open ? <FaTimes size={22} /> : <FaBars size={22} />}
        </button>
      </div>

      {/* Mobile Menu */}
      <AnimatePresence>
        {open && (
          <motion.div
            initial={{ opacity: 0, height: 0 }}
            animate={{ opacity: 1, height: 'auto' }}
            exit={{ opacity: 0, height: 0 }}
            transition={{ duration: 0.25 }}
            className="lg:hidden bg-[#2C1A0E]/98 backdrop-blur-md overflow-hidden"
          >
            <div className="px-4 py-4 flex flex-col gap-3">
              {navLinks.map((link) => (
                <a
                  key={link.href}
                  href={link.href}
                  onClick={() => setOpen(false)}
                  className="text-white/85 hover:text-[#D4B896] py-2 text-base font-['Source_Sans_3'] font-semibold border-b border-white/10 transition-colors"
                >
                  {link.label}
                </a>
              ))}
              <a
                href={`tel:${siteConfig.phoneClean}`}
                className="flex items-center justify-center gap-2 bg-[#7B4F2E] text-white py-3 rounded-full font-['Source_Sans_3'] font-semibold mt-2"
              >
                <FaPhone />
                Llamar: {siteConfig.phone}
              </a>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </header>
  )
}
