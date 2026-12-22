# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name aws-smithy-runtime
%global full_version 1.11.3
%global pkgname aws-smithy-runtime-1

Name:           rust-aws-smithy-runtime-1
Version:        1.11.3
Release:        %autorelease
Summary:        Rust crate "aws-smithy-runtime"
License:        Apache-2.0
URL:            https://github.com/smithy-lang/smithy-rs
#!RemoteAsset:  sha256:b8e6f5caf6fea86f8c2206541ab5857cfcda9013426cdbe8fa0098b9e2d32182
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(aws-smithy-async-1/default) >= 1.2.14
Requires:       crate(aws-smithy-http-0.63/default) >= 0.63.6
Requires:       crate(aws-smithy-observability-0.2/default) >= 0.2.6
Requires:       crate(aws-smithy-runtime-api-1/default) >= 1.12.1
Requires:       crate(aws-smithy-schema-0.1/default) >= 0.1.0
Requires:       crate(aws-smithy-types-1/default) >= 1.4.8
Requires:       crate(aws-smithy-types-1/http-body-0-4-x) >= 1.4.8
Requires:       crate(bytes-1/default) >= 1.11.1
Requires:       crate(fastrand-2/default) >= 2.3.0
Requires:       crate(http-0.2/default) >= 0.2.12
Requires:       crate(http-1/default) >= 1.3.1
Requires:       crate(http-body-0.4/default) >= 0.4.6
Requires:       crate(http-body-1/default) >= 1.0.1
Requires:       crate(http-body-util-0.1/default) >= 0.1.3
Requires:       crate(pin-project-lite-0.2/default) >= 0.2.14
Requires:       crate(pin-utils-0.1/default) >= 0.1.0
Requires:       crate(tokio-1/default) >= 1.49.0
Requires:       crate(tracing-0.1/default) >= 0.1.44

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "aws-smithy-runtime"

%package     -n %{name}+client
Summary:        New smithy runtime crate - feature "client"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aws-smithy-runtime-api-1/client) >= 1.12.1
Requires:       crate(aws-smithy-types-1/http-body-0-4-x) >= 1.4.8
Requires:       crate(aws-smithy-types-1/http-body-1-x) >= 1.4.8
Provides:       crate(%{pkgname}/client) = %{version}

%description -n %{name}+client
This metapackage enables feature "client" for the Rust aws-smithy-runtime crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+connector-hyper-0-14-x
Summary:        New smithy runtime crate - feature "connector-hyper-0-14-x"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aws-smithy-http-client-1/default) >= 1.1.12
Requires:       crate(aws-smithy-http-client-1/hyper-014) >= 1.1.12
Provides:       crate(%{pkgname}/connector-hyper-0-14-x) = %{version}

%description -n %{name}+connector-hyper-0-14-x
This metapackage enables feature "connector-hyper-0-14-x" for the Rust aws-smithy-runtime crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+default-https-client
Summary:        New smithy runtime crate - feature "default-https-client"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aws-smithy-http-client-1/default) >= 1.1.12
Requires:       crate(aws-smithy-http-client-1/rustls-aws-lc) >= 1.1.12
Provides:       crate(%{pkgname}/default-https-client) = %{version}

%description -n %{name}+default-https-client
This metapackage enables feature "default-https-client" for the Rust aws-smithy-runtime crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+http-auth
Summary:        New smithy runtime crate - feature "http-auth"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aws-smithy-runtime-api-1/http-auth) >= 1.12.1
Provides:       crate(%{pkgname}/http-auth) = %{version}

%description -n %{name}+http-auth
This metapackage enables feature "http-auth" for the Rust aws-smithy-runtime crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+legacy-test-util
Summary:        New smithy runtime crate - feature "legacy-test-util"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/connector-hyper-0-14-x) = %{version}
Requires:       crate(aws-smithy-http-client-1/legacy-test-util) >= 1.1.12
Requires:       crate(aws-smithy-http-client-1/test-util) >= 1.1.12
Requires:       crate(aws-smithy-runtime-api-1/test-util) >= 1.12.1
Requires:       crate(tracing-subscriber-0.3/default) >= 0.3.22
Requires:       crate(tracing-subscriber-0.3/env-filter) >= 0.3.22
Requires:       crate(tracing-subscriber-0.3/fmt) >= 0.3.22
Requires:       crate(tracing-subscriber-0.3/json) >= 0.3.22
Provides:       crate(%{pkgname}/legacy-test-util) = %{version}

%description -n %{name}+legacy-test-util
This metapackage enables feature "legacy-test-util" for the Rust aws-smithy-runtime crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rt-tokio
Summary:        New smithy runtime crate - feature "rt-tokio"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tokio-1/rt) >= 1.49.0
Provides:       crate(%{pkgname}/rt-tokio) = %{version}

%description -n %{name}+rt-tokio
This metapackage enables feature "rt-tokio" for the Rust aws-smithy-runtime crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+test-util
Summary:        New smithy runtime crate - feature "test-util"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/legacy-test-util) = %{version}
Requires:       crate(aws-smithy-http-client-1/test-util) >= 1.1.12
Requires:       crate(aws-smithy-runtime-api-1/test-util) >= 1.12.1
Requires:       crate(tracing-subscriber-0.3/default) >= 0.3.22
Requires:       crate(tracing-subscriber-0.3/env-filter) >= 0.3.22
Requires:       crate(tracing-subscriber-0.3/fmt) >= 0.3.22
Requires:       crate(tracing-subscriber-0.3/json) >= 0.3.22
Provides:       crate(%{pkgname}/test-util) = %{version}

%description -n %{name}+test-util
This metapackage enables feature "test-util" for the Rust aws-smithy-runtime crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tls-rustls
Summary:        New smithy runtime crate - feature "tls-rustls"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/connector-hyper-0-14-x) = %{version}
Requires:       crate(aws-smithy-http-client-1/default) >= 1.1.12
Requires:       crate(aws-smithy-http-client-1/legacy-rustls-ring) >= 1.1.12
Provides:       crate(%{pkgname}/tls-rustls) = %{version}

%description -n %{name}+tls-rustls
This metapackage enables feature "tls-rustls" for the Rust aws-smithy-runtime crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+wire-mock
Summary:        New smithy runtime crate - feature "wire-mock"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/legacy-test-util) = %{version}
Requires:       crate(aws-smithy-http-client-1/wire-mock) >= 1.1.12
Provides:       crate(%{pkgname}/wire-mock) = %{version}

%description -n %{name}+wire-mock
This metapackage enables feature "wire-mock" for the Rust aws-smithy-runtime crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
