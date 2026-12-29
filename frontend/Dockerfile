FROM node:22

WORKDIR /usr/src/app

COPY package*.json ./

RUN npm install --global npm@12.0.2 && npm install

COPY . .

EXPOSE 4200

CMD ["npx","ng", "serve", "--host", "0.0.0.0"]


