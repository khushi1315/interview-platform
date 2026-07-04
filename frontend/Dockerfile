FROM node:18-alpine

WORKDIR /app

# Copy package files
COPY package*.json ./

# Install dependencies (with legacy peer deps)
RUN npm install --legacy-peer-deps

# Copy source code
COPY . .

# Build the app (skip if no build script)
RUN npm run build || true

# Expose port
EXPOSE 3000

# Run the app
CMD ["npm", "start"]