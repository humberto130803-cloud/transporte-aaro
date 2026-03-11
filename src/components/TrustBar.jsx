import { motion } from 'framer-motion'
import { FaStar, FaShieldAlt, FaWhatsapp } from 'react-icons/fa'
import { MdVerified } from 'react-icons/md'
import { siteConfig } from '../siteConfig'

const trustItems = [
  { icon: <FaStar className="text-[#D4B896] text-2xl" />, value: '5.0 ★', label: 'Calificación Google' },
  { icon: <FaShieldAlt className="text-[#D4B896] text-2xl" />, value: 'Instalaciones', label: 'Limpias y Seguras' },
  { icon: <MdVerified className="text-[#D4B896] text-2xl" />, value: 'Trato', label: 'Humano y Cercano' },
  { icon: <FaWhatsapp className="text-[#D4B896] text-2xl" />, value: 'Respuesta', label: 'Rápida por WhatsApp' },
]

export default function TrustBar() {
  return (
    <section className="bg-[#2C1A0E] py-12">
      <div className="max-w-7xl mx-auto px-4 sm:px-6">
        <div className="grid grid-cols-2 lg:grid-cols-4 gap-6 lg:gap-8">
          {trustItems.map((item, i) => (
            <motion.div
              key={i}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.5, delay: i * 0.1 }}
              className="flex flex-col items-center text-center gap-2"
            >
              <div className="w-12 h-12 rounded-full bg-[#7B4F2E]/30 flex items-center justify-center">
                {item.icon}
              </div>
              <span className="font-['Libre_Baskerville'] font-bold text-white text-lg leading-tight">
                {item.value}
              </span>
              <span className="text-[#A67A5B] text-sm font-['Source_Sans_3']">{item.label}</span>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  )
}
