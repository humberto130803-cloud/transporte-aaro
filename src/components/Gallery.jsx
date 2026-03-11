import { motion } from 'framer-motion'

const galleryPhotos = [
  { src: '/photo_boxes1.jpg', alt: 'Carga preparada para mudanza' },
  { src: '/photo_mover1.jpg', alt: 'Trabajador organizando cajas' },
  { src: '/photo_packed.jpg', alt: 'Objetos embalados para mudanza' },
  { src: '/photo_storage.jpg', alt: 'Bodega de almacenamiento' },
]

const unsplashPhotos = [
  {
    src: 'https://images.unsplash.com/photo-1586528116311-ad8dd3c8310d?w=800&q=80',
    alt: 'Camión de mudanzas',
  },
  {
    src: 'https://images.unsplash.com/photo-1553413077-190dd305871c?w=800&q=80',
    alt: 'Mini depósito seguro',
  },
]

const allPhotos = [...galleryPhotos, ...unsplashPhotos]

export default function Gallery() {
  return (
    <section className="py-16 bg-[#2C1A0E]">
      <div className="max-w-7xl mx-auto px-4 sm:px-6">
        <div className="text-center mb-10">
          <motion.span
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.5 }}
            className="text-[#D4B896] text-sm font-['Source_Sans_3'] font-semibold tracking-widest uppercase"
          >
            Nuestro Trabajo
          </motion.span>
          <motion.h2
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.5, delay: 0.1 }}
            className="font-['Libre_Baskerville'] text-4xl font-bold text-white mt-3"
          >
            En Acción
          </motion.h2>
        </div>

        <div className="columns-2 sm:columns-3 gap-4 space-y-4">
          {allPhotos.map((photo, i) => (
            <motion.div
              key={i}
              initial={{ opacity: 0, scale: 0.95 }}
              whileInView={{ opacity: 1, scale: 1 }}
              viewport={{ once: true }}
              transition={{ duration: 0.5, delay: i * 0.08 }}
              className="break-inside-avoid overflow-hidden rounded-2xl"
            >
              <img
                src={photo.src}
                alt={photo.alt}
                className="w-full object-cover hover:scale-105 transition-transform duration-500"
                loading="lazy"
              />
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  )
}
