# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name crypto_secretbox
%global full_version 0.1.1
%global pkgname crypto-secretbox-0.1

Name:           rust-crypto-secretbox-0.1
Version:        0.1.1
Release:        %autorelease
Summary:        Rust crate "crypto_secretbox"
License:        Apache-2.0 OR MIT
URL:            https://github.com/RustCrypto/nacl-compat/tree/master/crypto_secretbox
#!RemoteAsset:  sha256:b9d6cf87adf719ddf43a805e92c6870a531aedda35ff640442cbaf8674e141e1
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(aead-0.5) >= 0.5.0
Requires:       crate(cipher-0.4) >= 0.4.0
Requires:       crate(generic-array-0.14/zeroize) >= 0.14.7
Requires:       crate(poly1305-0.8/default) >= 0.8.0
Requires:       crate(subtle-2) >= 2.0.0
Requires:       crate(zeroize-1) >= 1.0.0

Provides:       crate(%{pkgname}) = %{version}

%description
NaCl crypto_secretbox) authenticated encryption cipher as well as the libsodium variant of XChaCha20Poly1305
Source code for takopackized Rust crate "crypto_secretbox"

%package     -n %{name}+alloc
Summary:        Pure Rust implementation of the XSalsa20Poly1305 (a.k.a - feature "alloc"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aead-0.5/alloc) >= 0.5.0
Provides:       crate(%{pkgname}/alloc) = %{version}

%description -n %{name}+alloc
NaCl crypto_secretbox) authenticated encryption cipher as well as the libsodium variant of XChaCha20Poly1305
This metapackage enables feature "alloc" for the Rust crypto_secretbox crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+chacha20
Summary:        Pure Rust implementation of the XSalsa20Poly1305 (a.k.a - feature "chacha20"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(chacha20-0.9/default) >= 0.9.0
Requires:       crate(chacha20-0.9/zeroize) >= 0.9.0
Provides:       crate(%{pkgname}/chacha20) = %{version}

%description -n %{name}+chacha20
NaCl crypto_secretbox) authenticated encryption cipher as well as the libsodium variant of XChaCha20Poly1305
This metapackage enables feature "chacha20" for the Rust crypto_secretbox crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+default
Summary:        Pure Rust implementation of the XSalsa20Poly1305 (a.k.a - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/alloc) = %{version}
Requires:       crate(%{pkgname}/getrandom) = %{version}
Requires:       crate(%{pkgname}/salsa20) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
NaCl crypto_secretbox) authenticated encryption cipher as well as the libsodium variant of XChaCha20Poly1305
This metapackage enables feature "default" for the Rust crypto_secretbox crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+getrandom
Summary:        Pure Rust implementation of the XSalsa20Poly1305 (a.k.a - feature "getrandom"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/rand-core) = %{version}
Requires:       crate(aead-0.5/getrandom) >= 0.5.0
Provides:       crate(%{pkgname}/getrandom) = %{version}

%description -n %{name}+getrandom
NaCl crypto_secretbox) authenticated encryption cipher as well as the libsodium variant of XChaCha20Poly1305
This metapackage enables feature "getrandom" for the Rust crypto_secretbox crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+heapless
Summary:        Pure Rust implementation of the XSalsa20Poly1305 (a.k.a - feature "heapless"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aead-0.5/heapless) >= 0.5.0
Provides:       crate(%{pkgname}/heapless) = %{version}

%description -n %{name}+heapless
NaCl crypto_secretbox) authenticated encryption cipher as well as the libsodium variant of XChaCha20Poly1305
This metapackage enables feature "heapless" for the Rust crypto_secretbox crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rand-core
Summary:        Pure Rust implementation of the XSalsa20Poly1305 (a.k.a - feature "rand_core"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aead-0.5/rand-core) >= 0.5.0
Provides:       crate(%{pkgname}/rand-core) = %{version}

%description -n %{name}+rand-core
NaCl crypto_secretbox) authenticated encryption cipher as well as the libsodium variant of XChaCha20Poly1305
This metapackage enables feature "rand_core" for the Rust crypto_secretbox crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+salsa20
Summary:        Pure Rust implementation of the XSalsa20Poly1305 (a.k.a - feature "salsa20"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(salsa20-0.10/default) >= 0.10.0
Requires:       crate(salsa20-0.10/zeroize) >= 0.10.0
Provides:       crate(%{pkgname}/salsa20) = %{version}

%description -n %{name}+salsa20
NaCl crypto_secretbox) authenticated encryption cipher as well as the libsodium variant of XChaCha20Poly1305
This metapackage enables feature "salsa20" for the Rust crypto_secretbox crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+std
Summary:        Pure Rust implementation of the XSalsa20Poly1305 (a.k.a - feature "std"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/alloc) = %{version}
Requires:       crate(aead-0.5/std) >= 0.5.0
Provides:       crate(%{pkgname}/std) = %{version}

%description -n %{name}+std
NaCl crypto_secretbox) authenticated encryption cipher as well as the libsodium variant of XChaCha20Poly1305
This metapackage enables feature "std" for the Rust crypto_secretbox crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+stream
Summary:        Pure Rust implementation of the XSalsa20Poly1305 (a.k.a - feature "stream"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aead-0.5/stream) >= 0.5.0
Provides:       crate(%{pkgname}/stream) = %{version}

%description -n %{name}+stream
NaCl crypto_secretbox) authenticated encryption cipher as well as the libsodium variant of XChaCha20Poly1305
This metapackage enables feature "stream" for the Rust crypto_secretbox crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
