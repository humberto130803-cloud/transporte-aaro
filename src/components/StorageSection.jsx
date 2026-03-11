import { motion } from 'framer-motion'
import { FaLock, FaThermometerHalf, FaRegClock, FaExpandArrowsAlt, FaWhatsapp } from 'react-icons/fa'
import { siteConfig } from '../siteConfig'

const storageFeatures = [
  { icon: FaLock, title: 'Seguridad 24/7', desc: 'Instalaciones con vigilancia y acceso controlado.' },
  { icon: FaThermometerHalf, title: 'Ambiente limpio', desc: 'Espacios secos, limpios y bien ventilados.' },
  { icon: FaRegClock, title: 'Flexible', desc: 'Almacenamiento temporal o a largo plazo según su necesidad.' },
  { icon: FaExpandArrowsAlt, title: 'Múltiples tamaños', desc: 'Bodegas para objetos pequeños o grandes cargas.' },
]

export default function StorageSection() {
  return (
    <section className="py-20 bg-[#FAF7F2]">
      <div className="max-w-7xl mx-auto px-4 sm:px-6">
        <div className="grid lg:grid-cols-2 gap-12 items-center">
          {/* Text */}
          <motion.div
            initial={{ opacity: 0, x: -30 }}
            whileInView={{ opacity: 1, x: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.6 }}
          >
            <span className="text-[#7B4F2E] text-sm font-['Source_Sans_3'] font-semibold tracking-widest uppercase">
              Almacenamiento
            </span>
            <h2 className="font-['Libre_Baskerville'] text-4xl lg:text-5xl font-bold text-[#2C1A0E] mt-3 mb-4 leading-tight">
              Mini Depósitos
              <br />
              <em className="text-[#7B4F2E] not-italic">cómodos y seguros</em>
            </h2>
            <p className="text-[#8C6E56] font-['Source_Sans_3'] text-lg leading-relaxed mb-8">
              ¿Necesita guardar sus cosas durante una mudanza o por tiempo prolongado?
              Nuestras bodegas son limpias, accesibles y bien cuidadas.
              Varios de nuestros clientes destacan la calidad de nuestras instalaciones.
            </p>

            <div className="grid grid-cols-2 gap-4 mb-8">
              {storageFeatures.map((feat, i) => {
                const Icon = feat.icon
                return (
                  <motion.div
                    key={i}
                    initial={{ opacity: 0, y: 15 }}
                    whileInView={{ opacity: 1, y: 0 }}
                    viewport={{ once: true }}
                    transition={{ duration: 0.4, delay: i * 0.1 }}
                    className="bg-white rounded-2xl p-4 shadow-sm border border-[#D4B896]/20"
                  >
                    <Icon className="text-[#7B4F2E] text-xl mb-2" />
                    <div className="font-['Source_Sans_3'] font-bold text-[#2C1A0E] text-sm mb-1">{feat.title}</div>
                    <div className="text-[#8C6E56] text-xs font-['Source_Sans_3'] leading-snug">{feat.desc}</div>
                  </motion.div>
                )
              })}
            </div>

            <blockquote className="border-l-4 border-[#7B4F2E] pl-4 mb-8">
              <p className="font-['Libre_Baskerville'] italic text-[#2C1A0E] text-base">
                "Bodegas cómodas, limpias y accesibles."
              </p>
              <cite className="text-[#8C6E56] text-sm font-['Source_Sans_3'] mt-1 block">— Mery Cock, cliente verificada</cite>
            </blockquote>

            <a
              href={siteConfig.whatsapp}
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center gap-2 bg-[#7B4F2E] hover:bg-[#6B3E1E] text-white px-6 py-3 rounded-full font-['Source_Sans_3'] font-semibold shadow-md transition-all duration-200"
            >
              <FaWhatsapp />
              Consultar disponibilidad
            </a>
          </motion.div>

          {/* Image */}
          <motion.div
            initial={{ opacity: 0, x: 30 }}
            whileInView={{ opacity: 1, x: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.6, delay: 0.1 }}
            className="relative"
          >
            <div className="rounded-3xl overflow-hidden shadow-2xl">
              <img
                src={siteConfig.images.storage}
                alt="Mini depósitos Transporte AARO"
                className="w-full h-[500px] object-cover"
              />
              <div className="absolute inset-0 rounded-3xl bg-gradient-to-t from-[#2C1A0E]/40 to-transparent" />
            </div>
            {/* Bottom label */}
            <div className="absolute bottom-4 left-4 right-4 bg-white/90 backdrop-blur-sm rounded-2xl p-3 shadow-lg">
              <div className="flex items-center gap-2">
                <div className="w-8 h-8 rounded-full bg-[#6B7C45] flex items-center justify-center flex-shrink-0">
                  <FaLock className="text-white text-xs" />
                </div>
                <div>
                  <div className="font-['Source_Sans_3'] font-bold text-[#2C1A0E] text-sm">Acceso seguro</div>
                  <div className="text-[#8C6E56] text-xs font-['Source_Sans_3']">Instalaciones vigiladas y limpias</div>
                </div>
              </div>
            </div>
          </motion.div>
        </div>
      </div>
    </section>
  )
}
